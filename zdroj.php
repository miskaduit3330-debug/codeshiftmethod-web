<?php
// Code Shift Method – vráti riadky „Prišla z:“ pre upozornenia Miške.
// Použitie: require_once __DIR__ . '/zdroj.php';  potom  csm_zdroj_text()
if (!function_exists('csm_zdroj_text')) {
  function csm_zdroj_nazov($z) {
    $mapa = [
      'priamo' => 'priamo (napísala adresu alebo odkaz bez značky)',
      'facebook' => 'Facebook', 'fb' => 'Facebook',
      'fb-csm' => 'Facebook, stránka Code Shift Method',
      'fb-karty' => 'Facebook, stránka Code Shift Karty',
      'fb-narcizmus' => 'Facebook, skupina Narcizmus',
      'fb-osobny' => 'Facebook, Miškin osobný profil',
      'fb-skupiny' => 'Facebook, iná skupina',
      'instagram' => 'Instagram', 'ig' => 'Instagram',
      'tiktok' => 'TikTok', 'tt' => 'TikTok', 'tt-karty' => 'TikTok, karty',
      'youtube' => 'YouTube', 'yt' => 'YouTube, kanál Miška Duit', 'yt-karty' => 'YouTube, kanál Code Shift Karty',
      'google' => 'Google vyhľadávanie', 'seznam' => 'Seznam', 'bing' => 'Bing',
      'email' => 'e-mail', 'mailerlite' => 'e-mail (MailerLite)',
    ];
    $z = strtolower(trim($z));
    return $mapa[$z] ?? $z;
  }
  function csm_zdroj_text() {
    $raw = $_COOKIE['csm_zdroj'] ?? '';
    $d = json_decode($raw, true);
    if (!is_array($d) || empty($d['p'])) return "Prišla z: nevieme (prišla pred zapnutím sledovania alebo má vypnuté cookies)\n";
    $f = function ($x) {
      $t = csm_zdroj_nazov($x['z'] ?? '');
      if (!empty($x['k'])) $t .= ', kampaň ' . $x['k'];
      return strip_tags($t);
    };
    $p = $d['p']; $l = $d['l'] ?? $p;
    $out = 'Prišla z: ' . $f($l) . "\n";
    if (($p['z'] ?? '') !== ($l['z'] ?? '') || ($p['d'] ?? '') !== ($l['d'] ?? '')) {
      $out .= 'Prvýkrát na webe: ' . ($p['d'] ?? '?') . ' cez ' . $f($p) . ' (stránka ' . strip_tags($p['s'] ?? '/') . ")\n";
    }
    return $out;
  }
}
