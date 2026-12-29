<?php
/**
 * Plugin Name: R&M Contact Form
 * Description: The website's contact form. Saves each message as a lead, emails it, then shows the Thank You page. Shortcode: [rmd_contact_form]
 * Version: 0.1.0
 * Author: We Are Web Services
 */
defined( 'ABSPATH' ) || exit;

const RMD_FIELDS = array(
	'first'   => array( 'First Name', 'text', true ),
	'last'    => array( 'Last Name', 'text', true ),
	'email'   => array( 'Email', 'email', true ),
	'phone'   => array( 'Phone', 'tel', true ),
	'message' => array( 'Message', 'textarea', false ),
);

add_action( 'init', function () {
	register_post_type( 'rmd_lead', array(
		'labels'       => array( 'name' => 'Leads', 'singular_name' => 'Lead' ),
		'public'       => false,
		'show_ui'      => true,
		'menu_icon'    => 'dashicons-email',
		'supports'     => array( 'title', 'editor' ),
		'capabilities' => array( 'create_posts' => 'do_not_allow' ),
		'map_meta_cap' => true,
	) );
} );

/* Where messages go. Changed under Settings, General. */
add_action( 'admin_init', function () {
	register_setting( 'general', 'rmd_lead_email', array( 'sanitize_callback' => 'sanitize_email' ) );
	add_settings_field( 'rmd_lead_email', 'Send website messages to', function () {
		printf( '<input type="email" class="regular-text" name="rmd_lead_email" value="%s">', esc_attr( get_option( 'rmd_lead_email' ) ) );
	}, 'general' );
} );

function rmd_token( $time ) {
	return $time . '.' . wp_hash( 'rmd-form-' . $time );
}

add_shortcode( 'rmd_contact_form', function () {
	$out = '<form class="rmd-form" method="post" action="' . esc_url( admin_url( 'admin-post.php' ) ) . '">';
	if ( isset( $_GET['form_error'] ) ) {
		$out .= '<p class="rmd-form-error" role="alert">Your message was not sent. Please check the fields and try again, or call (361) 212-7252.</p>';
	}
	foreach ( RMD_FIELDS as $key => [ $label, $type, $required ] ) {
		$attrs = sprintf( 'id="rmd-%1$s" name="rmd_%1$s" placeholder="%2$s"%3$s', $key, esc_attr( $label ), $required ? ' required' : '' );
		$field = 'textarea' === $type ? "<textarea rows=\"5\" maxlength=\"3000\" $attrs></textarea>" : "<input type=\"$type\" maxlength=\"120\" $attrs>";
		$out  .= "<p class=\"rmd-f-$key\"><label class=\"screen-reader-text\" for=\"rmd-$key\">" . esc_html( $label ) . "</label>$field</p>";
	}
	$out .= '<p class="rmd-hp" aria-hidden="true"><label>Website <input type="text" name="rmd_website" tabindex="-1" autocomplete="off"></label></p>';
	$out .= '<input type="hidden" name="action" value="rmd_contact"><input type="hidden" name="rmd_t" value="' . esc_attr( rmd_token( time() ) ) . '">';
	return $out . '<p class="rmd-f-submit"><button type="submit" class="wp-element-button">Submit</button></p></form>';
} );

add_action( 'wp_head', function () {
	echo '<style>.rmd-form{display:grid;grid-template-columns:1fr 1fr;gap:.9rem}.rmd-form p{margin:0}.rmd-form input,.rmd-form textarea{width:100%;box-sizing:border-box;border:0;background:#e8e8e8;padding:.8rem 1rem;font:inherit}.rmd-f-message,.rmd-f-submit,.rmd-form-error{grid-column:1/-1}.rmd-f-submit button{border:0;cursor:pointer;font:inherit;font-weight:700}.rmd-hp{position:absolute;left:-9999px}@media(max-width:600px){.rmd-form{grid-template-columns:1fr}}</style>';
} );

function rmd_handle_contact() {
	$back = home_url( '/contact/' );
	// Bots fill the hidden field, or post faster than a person can type.
	$parts = explode( '.', sanitize_text_field( wp_unslash( $_POST['rmd_t'] ?? '' ) ) );
	$age   = time() - (int) $parts[0];
	$ok    = empty( $_POST['rmd_website'] ) && 2 === count( $parts ) && hash_equals( rmd_token( (int) $parts[0] ), implode( '.', $parts ) ) && $age >= 4;

	$data = array();
	foreach ( RMD_FIELDS as $key => [ $label, $type, $required ] ) {
		$raw          = wp_unslash( $_POST[ "rmd_$key" ] ?? '' );
		$raw          = is_string( $raw ) ? $raw : '';
		$data[ $key ] = 'textarea' === $type ? sanitize_textarea_field( $raw ) : sanitize_text_field( $raw );
		$ok           = $ok && ( ! $required || '' !== $data[ $key ] );
	}
	if ( ! $ok || ! is_email( $data['email'] ) ) {
		wp_safe_redirect( add_query_arg( 'form_error', 1, $back ) );
		exit;
	}

	$name = trim( $data['first'] . ' ' . $data['last'] );
	$body = "Name: $name\nEmail: {$data['email']}\nPhone: {$data['phone']}\n\n{$data['message']}";
	wp_insert_post( array( 'post_type' => 'rmd_lead', 'post_status' => 'private', 'post_title' => $name, 'post_content' => $body ) );
	$to = get_option( 'rmd_lead_email' ) ?: get_option( 'admin_email' );
	wp_mail( $to, "Website message from $name", $body, array( 'Reply-To: ' . $data['email'] ) );
	wp_safe_redirect( home_url( '/thank-you/' ) );
	exit;
}
add_action( 'admin_post_rmd_contact', 'rmd_handle_contact' );
add_action( 'admin_post_nopriv_rmd_contact', 'rmd_handle_contact' );
