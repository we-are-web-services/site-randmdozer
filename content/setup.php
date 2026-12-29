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
$activated = activate_plugin( 'rmd-contact/rmd-contact.php' );
if ( is_wp_error( $activated ) ) {
	exit( 'Plugin: ' . $activated->get_error_message() );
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
		'post_content'   => file_get_contents( "$dir/pages/{$p['slug']}.html" ),
		'comment_status' => 'closed',
		'meta_input'     => array(
			'rank_math_title'       => $p['seo_title'],
			'rank_math_description' => $p['seo_description'],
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
global $wp_rewrite;
$wp_rewrite->set_permalink_structure( '/%postname%/' );
$wp_rewrite->flush_rules();
echo count( $ids ) . " pages ready\n";
