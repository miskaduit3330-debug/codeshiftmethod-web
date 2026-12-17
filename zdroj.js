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
    function uloz() {
      var v = encodeURIComponent(JSON.stringify(data));
      document.cookie = 'csm_zdroj=' + v + '; path=/; max-age=' + 60 * 60 * 24 * 90 + '; SameSite=Lax; Secure';
    }
    function zmaz() { document.cookie = 'csm_zdroj=; path=/; max-age=0; SameSite=Lax; Secure'; }
    var S = 'csm_suhlas', suhlas = null;
    try { suhlas = localStorage.getItem(S); } catch (e) {}
    if (suhlas === 'ano') { uloz(); return; }
    if (suhlas === 'nie') { zmaz(); return; }
    // ešte sa nerozhodla: cookie neukladáme, kým nesúhlasí
    function lista() {
      var css = document.createElement('style');
      css.textContent = '#csmC{position:fixed;left:12px;right:12px;bottom:12px;z-index:100000;max-width:560px;margin:0 auto;background:#344936;color:#f6f1e7;border-radius:12px;padding:14px 16px;box-shadow:0 10px 30px rgba(0,0,0,.3);font:15px/1.45 Arial,sans-serif}'
        + '#csmC p{margin:0 0 10px}#csmC a{color:#e8cf9f}#csmC .r{display:flex;gap:8px;flex-wrap:wrap}'
        + '#csmC button{flex:1;min-width:120px;padding:10px 14px;border-radius:8px;font:700 15px Arial,sans-serif;cursor:pointer;border:1px solid #e8cf9f}'
        + '#csmC .a{background:#e8cf9f;color:#2b2b28}#csmC .n{background:transparent;color:#f6f1e7}';
      document.head.appendChild(css);
      var c = document.createElement('div'); c.id = 'csmC'; c.setAttribute('role', 'dialog'); c.setAttribute('aria-label', 'Súhlas s cookies');
      c.innerHTML = '<p>Používam jeden malý súbor cookie, aby som vedela, odkiaľ ste na web prišli (napríklad z Facebooku). Reklamné cookies nepoužívam. <a href="/ochrana-udajov.html">Viac info</a></p>'
        + '<div class="r"><button class="a" type="button">Súhlasím</button><button class="n" type="button">Nesúhlasím</button></div>';
      document.body.appendChild(c);
      c.querySelector('.a').onclick = function () { try { localStorage.setItem(S, 'ano'); } catch (e) {} uloz(); c.remove(); };
      c.querySelector('.n').onclick = function () { try { localStorage.setItem(S, 'nie'); } catch (e) {} zmaz(); c.remove(); };
    }
    if (document.body) lista(); else document.addEventListener('DOMContentLoaded', lista);
  } catch (e) {}
})();

/* Code Shift Method – vstupné okno: zošit zadarmo výmenou za e-mail.
   Ukáže sa raz za 14 dní, po 25 s, pri pokuse odísť (počítač) alebo po 60 % stránky (mobil). */
(function () {
  try {
    var p = location.pathname;
    if (/^\/(zosit|vypni-hlavu|checkout|stop|reset)/.test(p) || /[?&](paid|ok|session_id)=/.test(location.search)) return;
    var K = 'csm_vstup', T = 14 * 864e5;
    var ls = function (k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } };
    if (+ls(K) > Date.now() - T) return;
    var shown = false;
    function show() {
      if (shown) return; shown = true; ls(K, String(Date.now()));
      var css = document.createElement('style');
      css.textContent = '#csmV{position:fixed;inset:0;z-index:99999;background:rgba(20,28,21,.55);display:flex;align-items:center;justify-content:center;padding:16px;font-family:Georgia,serif}'
        + '#csmV .b{background:#f6f1e7;max-width:420px;width:100%;border-radius:14px;overflow:hidden;box-shadow:0 20px 60px rgba(0,0,0,.35);position:relative;animation:csmIn .35s ease}'
        + '@keyframes csmIn{from{transform:translateY(20px);opacity:0}to{transform:none;opacity:1}}'
        + '#csmV .h{background:#344936;color:#e8cf9f;text-align:center;padding:16px 40px;font:700 19px/1.2 Arial,sans-serif;letter-spacing:3px}'
        + '#csmV .c{padding:22px 24px 20px;color:#2b2b28}#csmV h3{margin:0 0 8px;font-size:24px;color:#344936}'
        + '#csmV p{margin:0 0 14px;font-size:16px;line-height:1.5}'
        + '#csmV input{width:100%;box-sizing:border-box;padding:12px;margin:0 0 10px;border:1px solid #cdbf9f;border-radius:8px;font-size:16px;background:#fff}'
        + '#csmV button.s{width:100%;padding:14px;border:0;border-radius:8px;background:#344936;color:#fff;font:700 16px Arial,sans-serif;cursor:pointer}'
        + '#csmV small{display:block;margin-top:10px;font-size:12px;color:#7a7060;line-height:1.4}'
        + '#csmV .x{position:absolute;top:8px;right:12px;background:none;border:0;color:#e8cf9f;font-size:26px;cursor:pointer;line-height:1}';
      document.head.appendChild(css);
      var d = document.createElement('div'); d.id = 'csmV';
      d.innerHTML = '<div class="b" role="dialog" aria-modal="true" aria-label="Zošit zadarmo"><button class="x" aria-label="Zavrieť">×</button>'
        + '<div class="h">CODE SHIFT METHOD</div><div class="c">'
        + '<h3>Hlava ti nedá pokoj?</h3>'
        + '<p>Pošlem ti zadarmo zošit <b>Vezmi si kontrolu späť</b>. Sú v ňom jednoduché nástroje, aj STOP.&nbsp;STOP.&nbsp;STOP., ktoré použiješ hneď, keď je ťažko.</p>'
        + '<form><input name="meno" placeholder="Meno (nemusíš)" autocomplete="given-name">'
        + '<input name="email" type="email" required placeholder="Tvoj e-mail" autocomplete="email">'
        + '<button class="s" type="submit">Pošli mi zošit</button></form>'
        + '<small>Zošit ti príde e-mailom. Občas ti napíšem aj niečo navyše, odhlásiť sa dá jedným slovom. Miška Duit</small></div></div>';
      document.body.appendChild(d);
      function close() { d.remove(); document.removeEventListener('keydown', esc); }
      function esc(e) { if (e.key === 'Escape') close(); }
      document.addEventListener('keydown', esc);
      d.querySelector('.x').onclick = close;
      d.addEventListener('click', function (e) { if (e.target === d) close(); });
      d.querySelector('form').onsubmit = function (e) {
        e.preventDefault();
        var f = e.target, btn = f.querySelector('button'); btn.disabled = true; btn.textContent = 'Posielam…';
        var n = new FormData(); n.append('meno', f.meno.value); n.append('email', f.email.value); n.append('v', 'web');
        var m = new FormData(); m.append('fields[email]', f.email.value); m.append('fields[name]', f.meno.value); m.append('ml-submit', '1'); m.append('anticsrf', 'true');
        try { fetch('https://assets.mailerlite.com/jsonp/2776335/forms/203959554252211494/subscribe', { method: 'POST', body: m, mode: 'no-cors' }); } catch (x) {}
        fetch('/zosit/notify.php', { method: 'POST', body: n }).then(function (r) {
          if (!r.ok) throw 0;
          d.querySelector('.c').innerHTML = '<h3>Hotovo 💌</h3><p>Zošit ti práve letí do schránky. Ak ho nevidíš, pozri aj Promoakcie alebo spam.</p><button class="s" type="button">Zavrieť</button>';
          d.querySelector('.c .s').onclick = close;
        }).catch(function () { btn.disabled = false; btn.textContent = 'Skús to ešte raz'; });
      };
    }
    setTimeout(show, 25000);
    document.addEventListener('mouseout', function (e) { if (!e.relatedTarget && e.clientY < 10) show(); });
    window.addEventListener('scroll', function () {
      var h = document.documentElement; if (window.innerWidth < 800 && h.scrollTop + window.innerHeight > h.scrollHeight * 0.6) show();
    }, { passive: true });
  } catch (e) {}
})();
