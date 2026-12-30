#!/bin/bash
# Puts the new R&M Dozer site on its cPanel account. Run as root on the server.
#   bash server-setup.sh check            read only: shows what is there
#   bash server-setup.sh install EMAIL    installs WordPress and the site (stops if WordPress is already there)
set -euo pipefail

U=${U:-randmdozer}
DOCROOT=${DOCROOT:-/home/$U/public_html}
WORK=${WORK:-/home/$U/rmd-setup}
URL=${URL:-https://www.randmdozer.com}
SRC=${SRC:-https://github.com/we-are-web-services/site-randmdozer/archive/refs/heads/claude/site-setup.tar.gz}
PHP=${PHP:-/opt/cpanel/ea-php83/root/usr/bin/php}
WPBIN=${WPBIN:-/usr/local/bin/wp}
UAPI=${UAPI:-/usr/bin/uapi}

wp() { sudo -u "$U" "$PHP" -d display_startup_errors=0 "$WPBIN" --path="$DOCROOT" "$@"; }

if [ "${1:-}" = check ]; then
	id "$U"
	echo "PHP: $("$PHP" -r 'echo PHP_VERSION;')"
	ls -l "$WPBIN"
	echo "Files in $DOCROOT:"; ls -A "$DOCROOT"
	df -h "$DOCROOT" | tail -1
	exit 0
fi

[ "${1:-}" = install ] && [[ "${2:-}" == *@*.* ]] || { echo "Use: bash server-setup.sh check | install EMAIL"; exit 1; }
EMAIL=$2
[ -d "$DOCROOT" ] || { echo "STOP: $DOCROOT does not exist."; exit 1; }
[ ! -e "$DOCROOT/wp-config.php" ] || { echo "STOP: WordPress is already in $DOCROOT. Nothing changed."; exit 1; }

api() { # uapi prints success or failure inside its answer, so read it
	"$UAPI" --user="$U" --output=json "$@" | python3 -c '
import json,sys
r=json.load(sys.stdin)["result"]
if not r["status"]: sys.exit("STOP: cPanel said: %s" % r["errors"])
d=r.get("data") or {}
print(d.get("prefix","") if isinstance(d,dict) else "")'
}

echo "1/6 Database"
PREFIX=$(api Mysql get_restrictions)
DB=${PREFIX}wp
DBPASS=$(openssl rand -hex 20)
api Mysql create_database name="$DB" >/dev/null
api Mysql create_user name="$DB" password="$DBPASS" >/dev/null
api Mysql set_privileges_on_database user="$DB" database="$DB" privileges="ALL PRIVILEGES" >/dev/null

echo "2/6 WordPress"
wp core download
printf '%s\n' "$DBPASS" | wp config create --dbname="$DB" --dbuser="$DB" --prompt=dbpass >/dev/null
openssl rand -hex 24 | wp core install --url="$URL" --title="R and M Dozer Service" --admin_user=cdt24 --admin_email="$EMAIL" --skip-email --prompt=admin_password >/dev/null
# Set both addresses outright: the installer can guess a folder onto the end.
wp option update siteurl "$URL" >/dev/null
wp option update home "$URL" >/dev/null

echo "3/6 Site files"
rm -rf "$WORK"; mkdir -p "$WORK"
if [ -f "$SRC" ]; then cp "$SRC" "$WORK/site.tar.gz"; else curl -sSfL -o "$WORK/site.tar.gz" "$SRC"; fi
tar -xzf "$WORK/site.tar.gz" -C "$WORK" --strip-components=1
mkdir -p "$DOCROOT/wp-content/uploads"
cp -R "$WORK/theme/rmd" "$DOCROOT/wp-content/themes/"
cp -R "$WORK/content/original/media/." "$DOCROOT/wp-content/uploads/"
chown -R "$U:$U" "$WORK" "$DOCROOT/wp-content/themes/rmd" "$DOCROOT/wp-content/uploads"

echo "4/6 Plugins"
for p in hello akismet; do wp plugin is-installed $p && wp plugin delete $p >/dev/null || true; done
wp plugin install ninja-forms wp-reviews-plugin-for-google simple-history duplicate-page code-snippets better-search-replace seo-by-rank-math wp-optimize updraftplus wps-hide-login --activate
wp plugin install postmark-approved-wordpress-plugin under-construction-page

echo "5/6 Pages, form and settings"
wp eval-file "$WORK/content/setup.php" --user=cdt24
wp option update whl_page wawswphiddenlogin >/dev/null
cat > "$DOCROOT/.htaccess.new" <<'H'
# BEGIN WordPress
<IfModule mod_rewrite.c>
RewriteEngine On
RewriteRule .* - [E=HTTP_AUTHORIZATION:%{HTTP:Authorization}]
RewriteBase /
RewriteRule ^index\.php$ - [L]
RewriteCond %{REQUEST_FILENAME} !-f
RewriteCond %{REQUEST_FILENAME} !-d
RewriteRule . /index.php [L]
</IfModule>
# END WordPress
H
[ -f "$DOCROOT/.htaccess" ] && cat "$DOCROOT/.htaccess" >> "$DOCROOT/.htaccess.new"
mv "$DOCROOT/.htaccess.new" "$DOCROOT/.htaccess"
chown "$U:$U" "$DOCROOT/.htaccess"; chmod 644 "$DOCROOT/.htaccess"

echo "6/6 Media Library (takes a few minutes)"
find "$DOCROOT/wp-content/uploads/2025" "$DOCROOT/wp-content/uploads/2026" -type f \( -iname '*.jpg' -o -iname '*.jpeg' -o -iname '*.png' -o -iname '*.webp' -o -iname '*.mp4' -o -iname '*.mov' \) -print0 2>/dev/null |
	while IFS= read -r -d '' f; do wp media import "$f" --skip-copy >/dev/null 2>&1 </dev/null || echo "  not added: ${f##*/}"; done

rm -rf "$WORK"
echo "DONE. Pages: $(wp post list --post_type=page --post_status=publish --format=count). Media: $(wp post list --post_type=attachment --format=count)."
