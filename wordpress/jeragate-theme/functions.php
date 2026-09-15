<?php
/**
 * Jeragate theme — minimal setup for a static single-page site.
 */

add_action( 'wp_enqueue_scripts', function () {
	wp_enqueue_style(
		'jeragate-style',
		get_stylesheet_uri(),
		array(),
		wp_get_theme()->get( 'Version' )
	);
	wp_enqueue_script(
		'jeragate-main',
		get_template_directory_uri() . '/assets/main.js',
		array(),
		wp_get_theme()->get( 'Version' ),
		array( 'strategy' => 'defer', 'in_footer' => true )
	);
} );

// Keep the page lean: drop emoji bootstrap and block-editor CSS the page never uses.
add_action( 'init', function () {
	remove_action( 'wp_head', 'print_emoji_detection_script', 7 );
	remove_action( 'wp_print_styles', 'print_emoji_styles' );
} );

add_action( 'wp_enqueue_scripts', function () {
	wp_dequeue_style( 'wp-block-library' );
	wp_dequeue_style( 'classic-theme-styles' );
	wp_dequeue_style( 'global-styles' );
}, 20 );
