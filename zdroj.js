/* Code Shift Method – odkiaľ človek prišiel.
   Uloží do cookie csm_zdroj prvý a posledný zdroj návštevy (90 dní).
   PHP formuláre ho potom pridajú do upozornenia pre Mišku ako „Prišla z:“. */
(function () {
  try {
    var q = new URLSearchParams(location.search);
    var zdroj = q.get('ref') || q.get('utm_source') || '';
    var kampan = q.get('utm_campaign') || '';
    if (!zdroj) {
      if (q.get('fbclid')) zdroj = 'facebook';
      else if (q.get('ttclid')) zdroj = 'tiktok';
      else if (q.get('gclid')) zdroj = 'google';
    }
    var r = document.referrer || '';
    var host = '';
    try { host = r ? new URL(r).hostname.replace(/^www\./, '') : ''; } catch (e) {}
    if (host === location.hostname.replace(/^www\./, '')) host = ''; // pohyb v rámci webu
    if (!zdroj && host) {
      if (/(^|\.)facebook\.com$|(^|\.)fb\.(com|me)$/.test(host)) zdroj = 'facebook';
      else if (/instagram\.com$/.test(host)) zdroj = 'instagram';
      else if (/tiktok\.com$/.test(host)) zdroj = 'tiktok';
      else if (/youtube\.com$|youtu\.be$/.test(host)) zdroj = 'youtube';
      else if (/(^|\.)google\./.test(host)) zdroj = 'google';
      else if (/seznam\.cz$/.test(host)) zdroj = 'seznam';
      else if (/bing\.com$/.test(host)) zdroj = 'bing';
      else if (/mail\.|gmail|outlook|centrum\.sk|azet\.sk/.test(host)) zdroj = 'email';
      else zdroj = host;
    }
    var stara = (document.cookie.match(/(?:^|; )csm_zdroj=([^;]*)/) || [])[1];
    var data = {};
    try { data = stara ? JSON.parse(decodeURIComponent(stara)) : {}; } catch (e) { data = {}; }
    var teraz = new Date().toISOString().slice(0, 10);
    var zaznam = { z: (zdroj || 'priamo').slice(0, 60), k: kampan.slice(0, 40), s: location.pathname.slice(0, 60), d: teraz };
    if (!data.p) data.p = zaznam;              // prvá návšteva
    if (zdroj || !data.l) data.l = zaznam;     // posledný známy zdroj (priama návšteva ho neprepíše)
    var v = encodeURIComponent(JSON.stringify(data));
    document.cookie = 'csm_zdroj=' + v + '; path=/; max-age=' + 60 * 60 * 24 * 90 + '; SameSite=Lax; Secure';
  } catch (e) {}
})();
