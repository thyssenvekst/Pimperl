<?php
/**
 * Kontaktformular W. Pimperl Bad & Design e.K.
 * Ersetzt das Jimdo-Formular. Läuft auf jedem Webspace mit PHP 7.4+ und eingerichtetem mail().
 * Felder wie im alten Formular: Anrede, Name, Angebots-/Rechnungsanschrift, Adresse Bauvorhaben,
 * Telefon, E-Mail, Eigentümer/Mieter/Verwalter, Nachricht, Datenschutzhinweis.
 * Vor dem Livegang prüfen: EMPFAENGER und ABSENDER (Absender muss eine Adresse der eigenen Domain sein).
 */
const EMPFAENGER = 'info@pimperl.de';
const ABSENDER   = 'webformular@pimperl.de';

header('X-Content-Type-Options: nosniff');
$wantsJson = isset($_SERVER['HTTP_ACCEPT']) && strpos($_SERVER['HTTP_ACCEPT'], 'application/json') !== false;

function antwort(bool $ok, array $fields, bool $json): void {
    if ($json) {
        header('Content-Type: application/json; charset=utf-8');
        http_response_code($ok ? 200 : 422);
        echo json_encode(['ok' => $ok, 'fields' => (object)$fields], JSON_UNESCAPED_UNICODE);
    } else {
        header('Location: ' . ($ok ? 'danke.html' : 'kontakt.html?fehler=1#anfrage'), true, 303);
    }
    exit;
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') { http_response_code(405); header('Allow: POST'); exit; }

$clean = function (string $k, int $max = 500): string {
    $v = isset($_POST[$k]) && is_string($_POST[$k]) ? trim($_POST[$k]) : '';
    $v = str_replace(["\r\n", "\r"], "\n", $v);
    return mb_substr($v, 0, $max);
};
$oneLine = function (string $v): string { return trim(preg_replace('/[\r\n\t]+/', ' ', $v)); };

// Spamschutz: verstecktes Feld muss leer bleiben, Absenden frühestens 3 Sekunden nach Seitenaufruf
if ($clean('website') !== '') antwort(true, [], $wantsJson);
$ts = (int)$clean('ts', 20); // Verweildauer auf der Seite in Millisekunden (per JavaScript gesetzt)
if ($ts > 0 && $ts < 3000) antwort(true, [], $wantsJson);

$d = [
    'anrede'      => $oneLine($clean('anrede', 20)),
    'name'        => $oneLine($clean('name', 120)),
    'anschrift'   => $oneLine($clean('anschrift', 300)),
    'bauvorhaben' => $oneLine($clean('bauvorhaben', 300)),
    'telefon'     => $oneLine($clean('telefon', 60)),
    'email'       => $oneLine($clean('email', 160)),
    'rolle'       => $oneLine($clean('rolle', 30)),
    'nachricht'   => $clean('nachricht', 5000),
];
$err = [];
foreach (['name' => 'Bitte geben Sie Ihren Namen an.', 'anschrift' => 'Bitte geben Sie die Anschrift an.', 'bauvorhaben' => 'Bitte geben Sie die Adresse des Bauvorhabens an.', 'telefon' => 'Bitte geben Sie eine Telefonnummer an.', 'nachricht' => 'Bitte beschreiben Sie Ihr Anliegen.'] as $k => $m) {
    if ($d[$k] === '') $err[$k] = $m;
}
if (!filter_var($d['email'], FILTER_VALIDATE_EMAIL)) $err['email'] = 'Bitte geben Sie eine gültige E-Mail-Adresse an.';
if (!in_array($d['rolle'], ['Eigentümer/in', 'Mieter/in', 'Verwalter/in'], true)) $err['rolle'] = 'Bitte wählen Sie eine Option.';
if (!in_array($d['anrede'], ['', 'Herr', 'Frau', 'Divers'], true)) $d['anrede'] = '';
if (empty($_POST['datenschutz'])) $err['datenschutz'] = 'Bitte bestätigen Sie den Datenschutzhinweis.';
if ($err) antwort(false, $err, $wantsJson);

$text = "Neue Anfrage über das Kontaktformular der Website\n\n"
      . "Anrede: {$d['anrede']}\nName: {$d['name']}\n"
      . "Angebots-/Rechnungsanschrift: {$d['anschrift']}\nAdresse Bauvorhaben: {$d['bauvorhaben']}\n"
      . "Telefon: {$d['telefon']}\nE-Mail: {$d['email']}\nIch bin: {$d['rolle']}\n\n"
      . "Nachricht:\n{$d['nachricht']}\n\n"
      . "Gesendet am " . date('d.m.Y \u\m H:i') . " Uhr. Datenschutzhinweis bestätigt.\n";
$betreff = '=?UTF-8?B?' . base64_encode('Anfrage über pimperl.de – ' . $d['name']) . '?=';
$kopf = implode("\r\n", [
    'From: W. Pimperl Website <' . ABSENDER . '>',
    'Reply-To: ' . $d['email'],
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=UTF-8',
    'Content-Transfer-Encoding: 8bit',
]);
$ok = @mail(EMPFAENGER, $betreff, $text, $kopf, '-f' . ABSENDER);
if (!$ok) {
    if ($wantsJson) { header('Content-Type: application/json; charset=utf-8'); http_response_code(500); echo json_encode(['ok' => false]); exit; }
    header('Location: kontakt.html?fehler=versand#anfrage', true, 303); exit;
}
antwort(true, [], $wantsJson);
