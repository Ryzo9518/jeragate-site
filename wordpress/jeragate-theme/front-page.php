<?php
/**
 * Front page: the static JeraGate homepage, with asset URLs rewritten
 * to this theme. Keep static-index.html in sync with the repo index.html.
 */
$theme_uri = trailingslashit( get_template_directory_uri() );
$home      = trailingslashit( home_url( '/' ) );
$html      = file_get_contents( get_template_directory() . '/static-index.html' );
if ( false === $html ) {
	status_header( 500 );
	echo 'JeraGate theme is missing static-index.html.';
	return;
}
$html = str_replace(
	array(
		'href="assets/',
		'src="assets/',
		'href="checklist/"',
		'href="./"',
		'href="llms.txt"',
	),
	array(
		'href="' . $theme_uri . 'assets/',
		'src="' . $theme_uri . 'assets/',
		'href="https://jeragate.co.za/checklist/"',
		'href="' . esc_url( $home ) . '"',
		'href="https://jeragate.co.za/llms.txt"',
	),
	$html
);
echo $html; // phpcs:ignore WordPress.Security.EscapeOutput.OutputNotEscaped
