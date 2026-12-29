<?php
defined( 'ABSPATH' ) || exit;

add_action( 'wp_enqueue_scripts', function () {
	$v = wp_get_theme()->get( 'Version' );
	wp_enqueue_style( 'rmd-icons', get_theme_file_uri( 'assets/icons.css' ), array(), $v );
	wp_enqueue_style( 'rmd', get_stylesheet_uri(), array(), $v );
	wp_enqueue_script( 'rmd', get_theme_file_uri( 'theme.js' ), array(), $v, true );
} );
add_action( 'after_setup_theme', function () {
	add_editor_style( array( 'assets/icons.css', 'style.css' ) );
} );

/*
 * Prototype only: Playground sites live under a path prefix and have no uploads.
 * RMD_MEDIA_BASE points the pages at the saved copy of the media in the repo.
 * On the live site the constant is not set and nothing is rewritten.
 */
add_filter( 'render_block', function ( $html ) {
	if ( defined( 'RMD_MEDIA_BASE' ) ) {
		$html = str_replace( '"/wp-content/uploads/', '"' . RMD_MEDIA_BASE, $html );
		$html = preg_replace_callback( '#href="/(?!/)([^"]*)"#', fn( $m ) => 'href="' . esc_url( home_url( '/' . $m[1] ) ) . '"', $html );
	}
	// Images without stored sizes still load lazily below the first screen.
	if ( false !== strpos( $html, 'rmd-gallery' ) || false !== strpos( $html, 'rmd-service' ) ) {
		$html = preg_replace( '#<img (?![^>]*loading=)#', '<img loading="lazy" ', $html );
	}
	return $html;
} );

/* Page titles and descriptions. Rank Math takes over once it is installed. */
add_filter( 'pre_get_document_title', function ( $title ) {
	if ( defined( 'RANK_MATH_VERSION' ) || ! is_singular() ) {
		return $title;
	}
	return get_post_meta( get_queried_object_id(), 'rank_math_title', true ) ?: $title;
} );
add_action( 'wp_head', function () {
	if ( defined( 'RANK_MATH_VERSION' ) || ! is_singular() ) {
		return;
	}
	$desc = get_post_meta( get_queried_object_id(), 'rank_math_description', true );
	if ( $desc ) {
		printf( '<meta name="description" content="%s">' . "\n", esc_attr( $desc ) );
	}
}, 1 );
add_filter( 'wp_robots', function ( $robots ) {
	if ( is_page( 'thank-you' ) ) {
		$robots['noindex'] = true;
	}
	return $robots;
} );

/* Colton's Google Analytics (confirmed his, 2026-12-29). Only on the real domain, so previews and test copies are not counted. */
add_action( 'wp_head', function () {
	$host = (string) wp_parse_url( home_url(), PHP_URL_HOST );
	if ( preg_replace( '/^www\./', '', $host ) !== 'randmdozer.com' || is_user_logged_in() ) {
		return;
	}
	echo '<script async src="https://www.googletagmanager.com/gtag/js?id=G-HK8ZTM46H1"></script>' . "\n";
	echo "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-HK8ZTM46H1');</script>\n";
} );
