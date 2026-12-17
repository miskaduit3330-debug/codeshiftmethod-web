#!/usr/bin/env python3
"""Do stiahnutého webu pridá sledovanie zdroja návštevy.
Použitie: python3 pridaj-zdroj.py <priečinok webu>
- do každej .html stránky vloží <script src="/zdroj.js" defer></script>
- v každom .php, ktoré posiela upozornenie Miške, pridá riadok „Prišla z:“
Vypíše, čo zmenilo; súbory, ktoré už úpravu majú, preskočí."""
import pathlib, re, sys

root = pathlib.Path(sys.argv[1])
TAG = '<script src="/zdroj.js" defer></script>'
MISKA = 'miskaduit3330@gmail.com'

for f in root.rglob('*.html'):
    t = f.read_text(encoding='utf-8', errors='surrogateescape')
    if 'zdroj.js' in t or '</head>' not in t.lower():
        continue
    i = t.lower().index('</head>')
    f.write_text(t[:i] + TAG + '\n' + t[i:], encoding='utf-8', errors='surrogateescape')
    print('html:', f.relative_to(root))

# mail('miskaduit3330@gmail.com', subject, $telo, ...)
pat = re.compile(r"^(?P<ind>[ \t]*)(?P<pre>[^\n]*?)\bmail\(\s*['\"]" + re.escape(MISKA) + r"['\"]\s*,(?P<rest>[^\n]*)$", re.M)
for f in root.rglob('*.php'):
    if f.name == 'zdroj.php':
        continue
    t = f.read_text(encoding='utf-8', errors='surrogateescape')
    if 'csm_zdroj_text' in t:
        continue
    m = pat.search(t)
    if not m:
        continue
    # tretí argument = telo správy (premenná)
    # nájdi premennú, ktorá stojí ako tretí argument
    parts, depth, cur = [], 0, ''
    for ch in m.group('rest'):
        if ch in '([': depth += 1
        if ch in ')]': depth -= 1
        if ch == ',' and depth == 0:
            parts.append(cur); cur = ''
        else:
            cur += ch
    parts.append(cur)
    telo = parts[1].strip() if len(parts) > 1 else ''
    if not re.fullmatch(r"\$[A-Za-z_]\w*", telo):
        print('POZOR, telo nie je premenná, uprav ručne:', f.relative_to(root), telo); continue
    ins = (f"{m.group('ind')}require_once $_SERVER['DOCUMENT_ROOT'] . '/zdroj.php';\n"
           f"{m.group('ind')}{telo} .= (strpos({telo}, '<') !== false ? '<br>' . nl2br(htmlspecialchars(csm_zdroj_text())) : \"\\n\" . csm_zdroj_text());\n")
    t = t[:m.start()] + ins + t[m.start():]
    f.write_text(t, encoding='utf-8', errors='surrogateescape')
    print('php:', f.relative_to(root), 'telo', telo)
