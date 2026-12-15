# Historické zadanie: Stripe TEST pre STOP. STOP. STOP.

> Toto je pôvodný implementačný brief, nie aktuálny stav projektu. Aplikačný Checkout, objednávková schéma a webhook sú odvtedy doplnené. Aktuálne výsledky testov a otvorené úlohy sú v `handover-claude.md` a `README.md`; tie majú prednosť. Skutočný Stripe Checkout/webhook E2E nebol overený.

## Stav k 15. 12. 2026

Projekt sa volá **STOP. STOP. STOP.** a patrí do ekosystému Code Shift Method. Vypni hlavu je existujúci 14-dňový digitálny produkt za €29. Obsah produktu existuje, ale jeho zákaznícka prístupová platforma, finálna URL a automatické e-maily zatiaľ nie sú nastavené.

V projekte je zriadená platformou spravovaná **Stripe sandbox integrácia**. Je určená len na testovanie. Server zatiaľ nemá aplikačný Checkout, order databázu ani implementovaný webhook. Nevykonávaj ostrú platbu, nezapínaj live režim a nevyhlasuj úspešnú integráciu, kým neprejdú testy.

## Kontext projektu

- Aktuálny projektový adresár: `/home/ubuntu/humanreset`.
- Existujúcu aplikáciu zachovaj. Nezačínaj nový projekt ani ju neprestavuj.
- Frontend: React 19, Vite, TypeScript.
- Backend: Express a tRPC.
- Databáza: Drizzle ORM a spravovaná MySQL kompatibilná databáza.
- Jazykové mutácie sú v `client/src/pages/Home.tsx`: slovenčina, čeština, angličtina a nemčina; prvá návšteva má predvoliť slovenčinu.
- Serverový vstupný bod: `server/_core/index.ts`. V súčasnosti sa globálny `express.json()` registruje pred ďalšími endpointmi. Stripe webhook musí dostať presné surové telo požiadavky ešte pred JSON parserom, inak nemožno bezpečne overiť podpis.
- Drizzle schéma je v `drizzle/schema.ts`; existuje úvodná migrácia `drizzle/0000_initial_users.sql`.
- Spravovaný server aj databáza sú zapnuté. Stripe sandbox premenné poskytuje platforma cez chránené prostredie. Nepíš ich do `.env`, logov, frontendu, screenshotov ani Git. Nepýtaj si od používateľky, aby ich vložila do chatu.
- Auto-publish je vypnutý. Projekt nezverejňuj.
- Užitočné príkazy: `pnpm test`, `pnpm check`, `pnpm build`; vývojový server používa port 3000.
- Databázové DDL a testovacie zápisy overuj v izolovanom prostredí `manus-webdev-test`. Spravovaná vývojová a produkčná databáza sú spoločné; nepoužívaj ich ako izolovanú testovaciu DB.

## Cieľ implementácie

Implementuj Stripe Checkout iba v TEST MODE pre existujúci produkt Vypni hlavu. Cena je €29. Všetka obchodná konfigurácia musí byť na serveri v centrálnom katalógu, nie natvrdo vo frontendovom kóde. Použi stabilné ID produktu, napríklad `vypni-hlavu-14d`, s lokalizovaným názvom a podporovanou menou. Neodhaduj ďalšie meny, cenu ani zľavy.

Checkout má zbierať zákaznícky e-mail priamo cez Stripe Checkout a vytvárať Checkout Session na serveri. Umožni promo kódy iba ak to nekomplikuje testovaciu konfiguráciu. Zákazník sa po zaplatení vráti na lokálnu success stránku a pri zrušení na cancel stránku. Otvor Checkout bezpečne v novom okne/kontekste a zobraz lokalizované hlásenie pri chybe alebo návrate.

**Zásadné pravidlo plnenia:** Po úspešnej platbe objednávka môže mať stav `paid_fulfillment_pending`. Nezobrazuj kurz, workbook, prístupové URL ani tlačidlo na neexistujúci obsah. Neukladaj ani nevymýšľaj falošnú URL. Používateľke a zákazníkovi jasne ukáž, že platba bola testovacie prostredie a doručenie produktu čaká na nakonfigurovanie. V testovacom reporte oddel stav platby od stavu doručenia.

## Odporúčaná hranica systému

Použi existujúcu spravovanú Stripe sandbox integráciu a jej webhook `POST /api/stripe/webhook`. Nepridávaj vlastné Stripe dashboard webhooky ani ďalšie platobné systémy. Over podpis webhooku nad presnými bajtmi raw request body a `STRIPE_WEBHOOK_SECRET`. Endpoint musí byť zaregistrovaný pred `express.json()`.

Ulož minimálne záznam objednávky s interným ID, `stripe_checkout_session_id` (unikátny), `stripe_payment_intent_id` (ak je dostupný), produktovým ID, identifikátorom/cenou produktu, menou, sumou v najmenšej menovej jednotke, emailom zákazníka, stavom platby, stavom plnenia a časmi vytvorenia/aktualizácie. Ulož spracované `stripe_event_id` s unikátnym indexom a výsledkom spracovania. Nedrž karty, CVC, expiráciu, surové payloady webhooku ani tajné kľúče. Opakovaný webhook musí byť idempotentný. Objednávku označ ako zaplatenú iba na základe overenej udalosti a potvrdeného Stripe stavu, nie podľa návratovej URL.

Platba a prístup k nákupu sú rozdielne veci. Kým nie je k dispozícii prihlasovanie zákazníka alebo bezpečný e-mailový prístup, nevytváraj verejnú stránku histórie nákupov vyhľadateľnú podľa e-mailu. E-mail objednávky môže byť dočasne uložený len na účel testovacieho záznamu. Priprav návrh mapovania na budúcu spoločnú Code Shift identitu, ale nevytváraj duplicitný systém účtov.

Testovacie platby nesmú zapnúť reálne entitlementy ani odosielať skutočné zákaznícke e-maily. Pre e-maily priprav provider-neutral rozhranie/adaptér, predvolene vypnutý, s idempotentným spustením až po potvrdenej platbe. Zatiaľ nevyberaj ani nekonfiguruj poskytovateľa. Predpokladaj, že dodávateľ a doména odosielateľa ešte nie sú zadané.

## Povinné testy

Použi oficiálne Stripe testovacie karty a udalosti. Tajomstvá ani čísla skutočných platobných kariet nepýtaj. Všetky testy musia byť jasne označené ako sandbox.

1. **Úspešná platba:** Checkout Session vznikne zo serverového katalógu; Stripe test platba prejde; webhook s platným podpisom uloží jednu zaplatenú objednávku; stav doručenia zostane `pending`; stránka neukáže, že kurz/workbook bol doručený.
2. **Zrušenie:** návrat z Checkout nastaví alebo zobrazí stav zrušenia; nevznikne zaplatená objednávka ani entitlement; opätovné spustenie Checkout funguje.
3. **Zlyhanie:** neúspešná test platba neudelí prístup a zobrazí zrozumiteľnú chybu. Ak Stripe alebo testovacia karta nedokáže doviesť zákazníka na požadovanú chybu v Checkout, popíš presný použiteľný testovací scenár a netvrď, že UI bolo overené.
4. **Duplicitný webhook:** rovnaké Stripe event ID a opakované doručenie nemenia počet objednávok ani prístupov.
5. **Obnovenie/návrat:** refresh success stránky a neskorší návrat načíta stav zo servera/DB podľa bezpečného session ID; URL sama o sebe neudeľuje prístup.
6. **Mobil:** otestuj Checkout a návrat na úzkom mobile viewport, prípadne reálnym Stripe sandbox redirect flow.
7. **Bezpečnostné negatívne testy:** nesprávny podpis odmietnutý; modifikované telo odmietnuté; neznámy produkt/mena/cena odmietnuté; žiadne tajomstvá v browser bundle, API odpovediach alebo logoch.
8. **Lokalizácia:** Checkout, success, cancel, chyby a pending-fulfillment text over v `sk`, `cs`, `en`, `de`. Stripe Checkout lokalizuj podľa locale, ktoré Stripe skutočne podporuje; ak ho nepodporuje, zaznamenaj fallback.

Pred aplikáciou migrácií na spravovanú databázu spusti test migrácie a order/webhook CRUD v izolovanom testovacom prostredí. Nepoužívaj produkčné Stripe kľúče a nespúšťaj zmeny na databáze bez jasne zdokumentovaného dôvodu.

## Budúca integrácia Thought Marketplace

Nezavádzaj ďalší Stripe account, ďalší katalog ani samostatnú identitu Marketplace. Udržuj katalog/price lookup, order ledger, webhook-idempotenciu a fulfillment adapter server-side ako znovupoužiteľné rozhrania. Použi stabilné product IDs a verziované hranice. Zdieľanú identitu, purchase history a jednotný entitlement store napoj až po dodaní vlastníkom schváleného identity/catalog API a pravidiel súhlasu. V tejto úlohe Marketplace nestavaj ani nepridávaj vymyslené produkty.

## Čo musí zostať otvorené

Vypni hlavu už existuje ako produkt, ale v tomto projekte zatiaľ nemáme jeho prístupovú platformu, finálnu URL, identifikátor kurzu pre provisionovanie prístupu, zákaznícky login ani zvoleného e-mailového dodávateľa. Preto môže byť testovacia objednávka zaznamenaná, no jej stav doručenia zostane čakajúci. Pred reálnou prevádzkou treba tieto časti napojiť a dokončiť bezpečnostné, právne, daňové a refund testy.

## Požadovaný výsledok práce

1. Implementovaný server-only test Checkout, raw signed webhook, minimálna DB schéma a migrácia, idempotentné order/event zápisy, pending-fulfillment status a lokalizované success/cancel/error stavy.
2. Automatické testy pre katalóg, validáciu, podpisy, event deduplikáciu, stavy a zákaz prístupu pri pending fulfillment.
3. Vyplnený test report pre všetkých 8 testovacích oblastí vyššie, s presným označením `passed`, `failed` alebo `not run` a dôkazom/komandou.
4. Aktualizované `README.md`, `architecture.md`, `requirements.md`, `.env.example` (iba prázdne mená premenných, žiadne hodnoty) a report o integráciách.
5. Zálohuj aktuálny zdroj vrátane migrácie a blank `.env.example`; vylúč `.git`, `node_modules`, `dist` a všetky skutočné `.env` súbory.
6. Nespúšťaj live režim, nepublikuj stránku, nezakladaj reálne platby, nemeníš identitu účtov, nevytváraj obsah ani URL na doručenie.
7. Ak nevieš vykonať skutočný Stripe sandbox flow alebo bezpečne otestovať managed DB, napíš to priamo. Nahrádzajúce unit testy nenazývaj kompletným E2E testom.

## Údaje, ktoré si treba vypýtať pred zapnutím doručenia

- Názov existujúcej course/platform služby, identifikátor Vypni hlavu a podporovaný spôsob vytvorenia prístupu.
- Reálna zákaznícka URL alebo URL vytvorená platformou až po konfigurácii.
- Rozhodnutie, či sa použije už existujúca Code Shift zákaznícka identita, alebo ktorá schválená platforma poskytne login.
- Schválený e-mailový poskytovateľ, doména odosielateľa a povinné texty pre potvrdenie, podporu, vrátenie peňazí a GDPR.
- Fakturačný subjekt, sídlo, VAT/DIČ, podpora, refund policy a potvrdené meny/ceny.

Tieto údaje ani tajné kľúče nevymýšľaj. Kľúče zadáva vlastník výhradne cez chránené konfiguračné rozhranie.
