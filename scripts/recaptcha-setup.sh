#!/bin/bash
# Turns on reCAPTCHA v3 for the Contact Us form. Run as root on the server:  bash recaptcha-setup.sh
# The keys are asked for and not shown on screen.
set -euo pipefail

U=${U:-randmdozer}
DOCROOT=${DOCROOT:-/home/$U/public_html}
PHP=${PHP:-/opt/cpanel/ea-php83/root/usr/bin/php}
WPBIN=${WPBIN:-/usr/local/bin/wp}

read -rsp "Paste the SITE key, then press Enter: " SITE; echo
read -rsp "Paste the SECRET key, then press Enter: " SECRET; echo
[[ "$SITE" =~ ^[A-Za-z0-9_-]{40}$ && "$SECRET" =~ ^[A-Za-z0-9_-]{40}$ && "$SITE" != "$SECRET" ]] ||
	{ echo "STOP: those do not look like two different reCAPTCHA keys. Nothing changed."; exit 1; }

printf '%s\n%s\n' "$SITE" "$SECRET" | sudo -u "$U" "$PHP" -d display_startup_errors=0 "$WPBIN" --path="$DOCROOT" eval '
$site = trim( fgets( STDIN ) );
$secret = trim( fgets( STDIN ) );
$form_id = 0;
foreach ( Ninja_Forms()->form()->get_forms() as $f ) {
	if ( "Contact Us" === $f->get_setting( "title" ) ) { $form_id = $f->get_id(); }
}
if ( ! $form_id ) { WP_CLI::error( "No Contact Us form. Nothing changed." ); }
$settings = get_option( "ninja_forms_settings", array() );
$settings["recaptcha_site_key_3"] = $site;
$settings["recaptcha_secret_key_3"] = $secret;
update_option( "ninja_forms_settings", $settings );
$action = null;
foreach ( Ninja_Forms()->form( $form_id )->get_actions() as $a ) {
	if ( "recaptcha" === $a->get_setting( "type" ) ) { $action = $a; }
}
if ( ! $action ) { $action = Ninja_Forms()->form( $form_id )->action()->get(); }
$action->update_settings( array( "type" => "recaptcha", "label" => "reCAPTCHA v3", "active" => 1, "score" => "0.5" ) );
$action->save();
WPN_Helper::delete_nf_cache( $form_id );
WPN_Helper::build_nf_cache( $form_id );
WP_CLI::success( "reCAPTCHA v3 is on for the Contact Us form." );
'
