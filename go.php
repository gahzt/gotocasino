<?php
// Klickmätning för utgående casinolänkar: /go/<casino>/?src=&sec=&pos=&el=
// Loggar klicket (utan cookies, utan IP) och skickar vidare. Målen kommer från go-links.php (golinks.py).
$links = require __DIR__ . '/go-links.php';
$clean = function ($v, $max = 40) {
    return substr(preg_replace('/[^a-z0-9_-]/', '', strtolower((string)$v)), 0, $max);
};
$slug = $clean($_GET['c'] ?? '', 60);
header('X-Robots-Tag: noindex, nofollow');
header('Cache-Control: no-store');
header('Referrer-Policy: no-referrer');
if (!isset($links[$slug])) {
    header('Location: /', true, 302);
    exit;
}
$src = $clean($_GET['src'] ?? '') ?: 'okand';
$sec = $clean($_GET['sec'] ?? '') ?: 'okand';
$pos = (int)($_GET['pos'] ?? 0);
$el  = $clean($_GET['el'] ?? '', 20) ?: 'okand';
[$plain, $aff] = $links[$slug];
$subid = substr("{$src}_{$sec}_{$pos}", 0, 50);
$target = $aff !== '' ? str_replace('{subid}', rawurlencode($subid), $aff) : $plain;

$ua = $_SERVER['HTTP_USER_AGENT'] ?? '';
if ($ua !== '' && !preg_match('/bot|crawl|spider|slurp|preview|facebookexternalhit|headless|monitor|curl|wget/i', $ua)) {
    $dev = preg_match('/iPad|Tablet/i', $ua) ? 'surfplatta' : (preg_match('/Mobi|Android|iPhone/i', $ua) ? 'mobil' : 'dator');
    $dir = dirname(__DIR__) . '/gotocasino-clicks';
    if (!is_dir($dir)) @mkdir($dir, 0750, true);
    $row = [gmdate('Y-m-d H:i:s'), $slug, $src, $sec, $pos, $el, $dev, $aff !== '' ? 'aff' : 'vanlig'];
    @file_put_contents($dir . '/' . gmdate('Y-m') . '.csv', implode(',', $row) . "\n", FILE_APPEND | LOCK_EX);
}
header('Location: ' . $target, true, 302);
