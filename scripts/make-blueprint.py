"""Writes blueprint.json. Usage: python3 scripts/make-blueprint.py <branch>"""
import json, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
BRANCH = sys.argv[1] if len(sys.argv) > 1 else 'main'
RAW = f'https://raw.githubusercontent.com/we-are-web-services/site-randmdozer/{BRANCH}/'
steps, dirs = [{'step': 'login', 'username': 'admin', 'password': 'password'}], set()

def copy(src, dest):
    parent = dest.rsplit('/', 1)[0]
    if parent not in dirs:
        dirs.add(parent)
        steps.append({'step': 'mkdir', 'path': parent})
    steps.append({'step': 'writeFile', 'path': dest, 'data': {'resource': 'url', 'url': RAW + src}})

# Ninja Forms and the standard plugins (waws-hub/docs/standard-plugins.md). The inactive ones only matter on the real server.
for slug, on in [('ninja-forms', True), ('wp-reviews-plugin-for-google', True), ('simple-history', True), ('duplicate-page', True), ('code-snippets', True),
                 ('better-search-replace', True), ('seo-by-rank-math', True), ('wp-optimize', True), ('updraftplus', False),
                 ('wps-hide-login', False), ('postmark-approved-wordpress-plugin', False), ('under-construction-page', False)]:
    steps.append({'step': 'installPlugin', 'pluginData': {'resource': 'wordpress.org/plugins', 'slug': slug},
                  'options': {'activate': on}})
steps.append({'step': 'runPHP', 'code': "<?php require '/wordpress/wp-load.php'; require_once ABSPATH . 'wp-admin/includes/plugin.php';"
              " require_once ABSPATH . 'wp-admin/includes/file.php'; delete_plugins( array( 'hello.php', 'akismet/akismet.php' ) );"})
for base, dest in [('theme/rmd', '/wordpress/wp-content/themes/rmd')]:
    for f in sorted((ROOT / base).rglob('*')):
        if f.is_file():
            copy(f.relative_to(ROOT).as_posix(), f'{dest}/{f.relative_to(ROOT / base).as_posix()}')
copy('content/pages.json', '/wordpress/rmd-content/pages.json')
copy('content/contact-form.json', '/wordpress/rmd-content/contact-form.json')
copy('content/setup.php', '/wordpress/rmd-content/setup.php')
for f in sorted((ROOT / 'content/pages').glob('*.html')):
    copy(f'content/pages/{f.name}', f'/wordpress/rmd-content/pages/{f.name}')
steps.append({'step': 'defineWpConfigConsts', 'consts': {'RMD_MEDIA_BASE': RAW + 'content/original/media/'}})
steps.append({'step': 'runPHP', 'code': "<?php require '/wordpress/wp-load.php'; require '/wordpress/rmd-content/setup.php';"})

(ROOT / 'blueprint.json').write_text(json.dumps({
    '$schema': 'https://playground.wordpress.net/blueprint-schema.json',
    'landingPage': '/', 'preferredVersions': {'php': '8.3', 'wp': 'latest'},
    'features': {'networking': True}, 'steps': steps}, indent=1) + '\n')
