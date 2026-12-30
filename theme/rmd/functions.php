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

/* Page titles and descriptions. Rank Math takes over once it is set up and running. */
add_filter( 'pre_get_document_title', function ( $title ) {
	if ( class_exists( 'RankMath\\Frontend\\Frontend', false ) || ! is_singular() ) {
		return $title;
	}
	return get_post_meta( get_queried_object_id(), 'rank_math_title', true ) ?: $title;
} );
add_action( 'wp_head', function () {
	if ( class_exists( 'RankMath\\Frontend\\Frontend', false ) || ! is_singular() ) {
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

/* Business details for search engines, as the old site had on Home and Contact. The number is Colton's only one (2026-12-29). */
add_action( 'wp_head', function () {
	if ( ! is_front_page() && ! is_page( 'contact' ) ) {
		return;
	}
	$services = array(
		'land-clearing'       => 'Land Clearing',
		'brush-clearing'      => 'Brush Clearing',
		'pond-lakes'          => 'Pond & Lake Construction',
		'land-grading'        => 'Land Grading',
		'fence-line-clearing' => 'Fence Line Clearing',
	);
	$offers = array();
	foreach ( $services as $slug => $name ) {
		$offers[] = array( '@type' => 'Offer', 'itemOffered' => array( '@type' => 'Service', 'name' => $name, 'url' => home_url( "/$slug/" ) ) );
	}
	$data = array(
		'@context'        => 'https://schema.org',
		'@type'           => 'LocalBusiness',
		'name'            => 'R&M Dozer Service, LLC',
		'url'             => home_url( '/' ),
		'telephone'       => '(361) 212-7252',
		'address'         => array( '@type' => 'PostalAddress', 'addressLocality' => 'Goliad', 'addressRegion' => 'TX', 'addressCountry' => 'US' ),
		'areaServed'      => 'Goliad, TX',
		'openingHours'    => 'Mo-Su 00:00-23:59',
		'sameAs'          => array( 'https://facebook.com/randmdozerservice/', 'https://share.google/DociNfDylxoyASXMl' ),
		'hasOfferCatalog' => array( '@type' => 'OfferCatalog', 'name' => 'Our Services', 'itemListElement' => $offers ),
	);
	echo '<script type="application/ld+json">' . wp_json_encode( $data, JSON_HEX_TAG | JSON_UNESCAPED_SLASHES ) . '</script>' . "\n";
} );

/* The old site's one redirect. */
add_action( 'template_redirect', function () {
	if ( '/pads' === untrailingslashit( (string) wp_parse_url( $_SERVER['REQUEST_URI'] ?? '', PHP_URL_PATH ) ) ) {
		wp_safe_redirect( home_url( '/land-grading/' ), 301 );
		exit;
	}
} );

/* Browser tab icon, until a Site Icon is chosen in the dashboard. */
add_action( 'wp_head', function () {
	if ( ! has_site_icon() ) {
		$base = defined( 'RMD_MEDIA_BASE' ) ? RMD_MEDIA_BASE : home_url( '/wp-content/uploads/' );
		echo '<link rel="icon" href="' . esc_url( $base . '2025/09/favicon.webp' ) . '">' . "\n";
	}
} );

/* The footer's copyright year follows the calendar, as on the old site. */
add_filter( 'render_block', function ( $html ) {
	return str_contains( $html, 'rmd-legal' ) ? preg_replace( '/© \d{4}/u', '© ' . wp_date( 'Y' ), $html ) : $html;
} );

/* The picture shown when the home page is shared, as on the old site. Rank Math finds its own for the other pages. */
add_action( 'wp_head', function () {
	if ( is_front_page() ) {
		$base = defined( 'RMD_MEDIA_BASE' ) ? RMD_MEDIA_BASE : home_url( '/wp-content/uploads/' );
		echo '<meta property="og:image" content="' . esc_url( $base . '2025/09/IMG_5756.jpg' ) . '">' . "\n";
	}
} );

/*
 * Google reviews come from Trustindex ("Widgets for Google Reviews") once the business is connected and its widget is
 * set up in the dashboard. Until then the reviews typed into the page are shown.
 */
add_filter( 'render_block', function ( $html, $block ) {
	global $trustindex_pm_google;
	$classes = explode( ' ', $block['attrs']['className'] ?? '' );
	if ( ! in_array( 'rmd-reviews', $classes, true ) || ! is_object( $trustindex_pm_google )
		|| ! $trustindex_pm_google->is_noreg_linked() || ! $trustindex_pm_google->getWidgetOption( 'widget-setted-up' ) ) {
		return $html;
	}
	return '<div class="rmd-trustindex">' . do_shortcode( '[trustindex no-registration=google]' ) . '</div>';
}, 20, 2 );
