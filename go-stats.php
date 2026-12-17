<?php
// Klickstatistik: /go-stats.php?key=NYCKEL[&m=2026-12][&csv=1]
// Nyckeln ligger i ../gotocasino-clicks/key.txt (skapas första gången sidan öppnas, läs den i Hostingers filhanterare).
header('X-Robots-Tag: noindex, nofollow');
header('Cache-Control: no-store');
$dir = dirname(__DIR__) . '/gotocasino-clicks';
if (!is_dir($dir)) @mkdir($dir, 0750, true);
$keyfile = $dir . '/key.txt';
if (!is_file($keyfile)) @file_put_contents($keyfile, bin2hex(random_bytes(16)) . "\n");
$key = trim((string)@file_get_contents($keyfile));
if ($key === '' || !hash_equals($key, (string)($_GET['key'] ?? ''))) {
    http_response_code(403);
    exit('Saknar giltig nyckel.');
}
$m = preg_match('/^\d{4}-\d{2}$/', $_GET['m'] ?? '') ? $_GET['m'] : gmdate('Y-m');
$file = "$dir/$m.csv";
$rows = is_file($file) ? array_map(fn($l) => explode(',', $l), file($file, FILE_IGNORE_NEW_LINES | FILE_SKIP_EMPTY_LINES)) : [];
if (!empty($_GET['csv'])) {
    header('Content-Type: text/csv; charset=utf-8');
    header("Content-Disposition: attachment; filename=klick-$m.csv");
    echo "tid_utc,casino,sida,del,plats,element,enhet,lank\n";
    if (is_file($file)) readfile($file);
    exit;
}
$count = function (callable $f) use ($rows) {
    $c = [];
    foreach ($rows as $r) { $k = $f($r); $c[$k] = ($c[$k] ?? 0) + 1; }
    arsort($c);
    return $c;
};
$tables = [
    'Per casino' => $count(fn($r) => $r[1]),
    'Per sida' => $count(fn($r) => $r[2]),
    'Per sida, del och plats' => $count(fn($r) => "$r[2] / $r[3] / plats $r[4]"),
    'Per element' => $count(fn($r) => $r[5]),
    'Per enhet' => $count(fn($r) => $r[6]),
    'Per dag' => $count(fn($r) => substr($r[0], 0, 10)),
];
$h = fn($s) => htmlspecialchars((string)$s, ENT_QUOTES, 'UTF-8');
echo '<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><title>Klick ' . $h($m) . '</title>';
echo '<style>body{font:15px system-ui;margin:2em;max-width:900px}table{border-collapse:collapse;margin:0 0 2em}td{border-bottom:1px solid #ddd;padding:4px 12px}td:last-child{text-align:right}</style>';
echo '<h1>Utgående klick ' . $h($m) . ': ' . count($rows) . '</h1>';
echo '<p><a href="?key=' . $h($key) . '&m=' . $h($m) . '&csv=1">Ladda ner CSV</a></p>';
foreach ($tables as $title => $c) {
    echo '<h2>' . $h($title) . '</h2><table>';
    foreach (array_slice($c, 0, 50, true) as $k => $v) echo '<tr><td>' . $h($k) . '</td><td>' . $v . '</td></tr>';
    echo '</table>';
}
