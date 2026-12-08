<?php
// Счётчик посещений парка: принимает одно событие от src/stats.js и дописывает строку в журнал месяца.
// Без cookies. IP не хранится: уникальность — короткий хэш (секрет + день + IP + браузер),
// он меняется каждый день и обратно не раскрывается.
// Журналы — в папке .stats рядом с сайтом, закрытой от веба: .stats/ГГГГ-ММ.jsonl. Отчёт — tools/stats.py.
// (Домашняя папка не подходит: у PHP на хостинге своя изолированная /home, по SSH её не видно.)

header('Cache-Control: no-store');
if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); exit; }

$raw = file_get_contents('php://input', false, null, 0, 4096);
$in = json_decode($raw, true);
$events = array('view', 'card', 'animate', 'filter', 'search', 'theme', 'intro', 'install', 'leave');
if (!is_array($in) || !isset($in['e']) || !in_array($in['e'], $events, true)) { http_response_code(400); exit; }

function clip($v, $n) { return is_scalar($v) ? mb_substr((string)$v, 0, $n) : null; }

$dir = __DIR__ . '/.stats';
if (!is_dir($dir)) @mkdir($dir, 0700, true);
if (!is_file("$dir/.htaccess")) @file_put_contents("$dir/.htaccess", "Require all denied\n");
$secretFile = "$dir/secret";
if (!is_file($secretFile)) @file_put_contents($secretFile, bin2hex(random_bytes(16)));
$secret = (string)@file_get_contents($secretFile);

$ua = isset($_SERVER['HTTP_USER_AGENT']) ? $_SERVER['HTTP_USER_AGENT'] : '';
$ip = isset($_SERVER['REMOTE_ADDR']) ? $_SERVER['REMOTE_ADDR'] : '';
$day = gmdate('Y-m-d');

$browser = 'other';
foreach (array('Edg/' => 'Edge', 'OPR/' => 'Opera', 'YaBrowser' => 'Yandex', 'Firefox/' => 'Firefox', 'Chrome/' => 'Chrome', 'Safari/' => 'Safari') as $k => $name) {
  if (strpos($ua, $k) !== false) { $browser = $name; break; }
}
$os = 'other';
foreach (array('Android' => 'Android', 'iPhone' => 'iOS', 'iPad' => 'iOS', 'Windows' => 'Windows', 'Mac OS X' => 'macOS', 'Linux' => 'Linux') as $k => $name) {
  if (strpos($ua, $k) !== false) { $os = $name; break; }
}

$row = array(
  'ts' => gmdate('Y-m-d\TH:i:s\Z'),
  'u' => substr(hash('sha256', "$secret|$day|$ip|$ua"), 0, 12),
  'v' => clip(isset($in['v']) ? $in['v'] : '', 16),
  'e' => $in['e'],
  'd' => clip(isset($in['d']) ? $in['d'] : null, 80),
  'ref' => clip(isset($in['ref']) ? $in['ref'] : null, 200),
  'lang' => clip(isset($in['lang']) ? $in['lang'] : null, 16),
  'tz' => clip(isset($in['tz']) ? $in['tz'] : null, 40),
  'scr' => clip(isset($in['scr']) ? $in['scr'] : null, 12),
  'pwa' => !empty($in['pwa']) ? 1 : 0,
  't' => isset($in['t']) ? (int)$in['t'] : null,
  'br' => $browser,
  'os' => $os,
  'bot' => preg_match('/bot|crawl|spider|slurp|headless|lighthouse|preview/i', $ua) ? 1 : 0,
);
$row = array_filter($row, function ($x) { return $x !== null && $x !== ''; });
@file_put_contents("$dir/" . gmdate('Y-m') . '.jsonl', json_encode($row, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES) . "\n", FILE_APPEND | LOCK_EX);
http_response_code(204);
