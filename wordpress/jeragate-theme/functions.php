<?php
/**
 * JeraGate theme — static marketing site served from this theme folder.
 */

add_action( 'wp_enqueue_scripts', function () {
	$ver = wp_get_theme()->get( 'Version' );
	$uri = get_template_directory_uri();
	wp_enqueue_style( 'jeragate-tokens', $uri . '/assets/tokens.css', array(), $ver );
	wp_enqueue_style( 'jeragate-style', $uri . '/assets/site.css', array( 'jeragate-tokens' ), $ver );
	wp_enqueue_script( 'jeragate-site', $uri . '/assets/site.js', array(), $ver, array( 'strategy' => 'defer', 'in_footer' => true ) );
	wp_enqueue_script( 'jeragate-campaign', $uri . '/assets/campaign.js', array(), $ver, array( 'strategy' => 'defer', 'in_footer' => true ) );
} );

add_action( 'init', function () {
	remove_action( 'wp_head', 'print_emoji_detection_script', 7 );
	remove_action( 'wp_print_styles', 'print_emoji_styles' );
} );

add_action( 'wp_enqueue_scripts', function () {
	wp_dequeue_style( 'wp-block-library' );
	wp_dequeue_style( 'classic-theme-styles' );
	wp_dequeue_style( 'global-styles' );
}, 20 );
