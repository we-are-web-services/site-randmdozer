<?php
/**
 * Creates the site's pages and settings from content/pages/ and content/pages.json.
 * Playground runs it through blueprint.json. On a server: wp eval-file setup.php --user=<admin>
 * after the theme, the plugin and the media are in place. Running it again updates the same pages.
 */
if ( ! defined( 'ABSPATH' ) ) {
	require '/wordpress/wp-load.php';
}
$dir = defined( 'RMD_CONTENT_DIR' ) ? RMD_CONTENT_DIR : __DIR__;

require_once ABSPATH . 'wp-admin/includes/plugin.php';
switch_theme( 'rmd' );
if ( ! function_exists( 'Ninja_Forms' ) ) {
	exit( 'Install and activate Ninja Forms first.' );
}

/* The contact form, from contact-form.json. An existing "Contact Us" form is left as it is. */
$form_id = 0;
foreach ( Ninja_Forms()->form()->get_forms() as $form ) {
	if ( 'Contact Us' === $form->get_setting( 'title' ) ) {
		$form_id = $form->get_id();
	} elseif ( 'Contact Me' === $form->get_setting( 'title' ) ) {
		$form->delete(); // The plugin's sample form.
	}
}
if ( ! $form_id ) {
	$form_id = Ninja_Forms()->form()->import_form( file_get_contents( "$dir/contact-form.json" ) );
}
if ( ! $form_id ) {
	exit( 'The contact form could not be created.' );
}

kses_remove_filters(); // Page markup includes video and the map frame.
$ids = array();
foreach ( json_decode( file_get_contents( "$dir/pages.json" ), true ) as $p ) {
	$existing = get_page_by_path( $p['slug'] );
	$id       = wp_insert_post( wp_slash( array(
		'ID'             => $existing ? $existing->ID : 0,
		'post_type'      => 'page',
		'post_status'    => 'publish',
		'post_name'      => $p['slug'],
		'post_title'     => $p['name'],
		'post_content'   => str_replace( '[ninja_form id=1]', "[ninja_form id=$form_id]", file_get_contents( "$dir/pages/{$p['slug']}.html" ) ),
		'comment_status' => 'closed',
		'meta_input'     => array(
			'rank_math_title'       => $p['seo_title'],
			'rank_math_description' => $p['seo_description'],
			'rank_math_facebook_image' => ( defined( 'RMD_MEDIA_BASE' ) ? RMD_MEDIA_BASE : home_url( '/wp-content/uploads/' ) ) . '2025/09/IMG_5756.jpg',
		),
	) ), true );
	if ( is_wp_error( $id ) ) {
		exit( $id->get_error_message() );
	}
	$ids[ $p['slug'] ] = $id;
}

foreach ( array( get_page_by_path( 'sample-page' ), get_page_by_path( 'hello-world', OBJECT, 'post' ) ) as $sample ) {
	if ( $sample ) {
		wp_delete_post( $sample->ID, true );
	}
}
update_option( 'blogname', 'R and M Dozer Service' );
update_option( 'blogdescription', 'Premium Land Grading Services for Over 40 Years' );
update_option( 'show_on_front', 'page' );
update_option( 'page_on_front', $ids['home'] );
update_option( 'timezone_string', 'America/Chicago' );

/* Rank Math writes nothing to the pages until its account step is done or skipped. */
if ( defined( 'RANK_MATH_VERSION' ) ) {
	update_option( 'rank_math_registration_skip', true );
	// Keep the thank-you page out of search results, and share the home page with the old site's picture.
	update_post_meta( $ids['thank-you'], 'rank_math_robots', array( 'noindex' ) );
	$titles                     = (array) get_option( 'rank-math-options-titles', array() );
	$titles['open_graph_image'] = ( defined( 'RMD_MEDIA_BASE' ) ? RMD_MEDIA_BASE : home_url( '/wp-content/uploads/' ) ) . '2025/09/IMG_5756.jpg';
	update_option( 'rank-math-options-titles', $titles );
}
global $wp_rewrite;
$wp_rewrite->set_permalink_structure( '/%postname%/' );
$wp_rewrite->flush_rules();
echo count( $ids ) . " pages ready\n";
