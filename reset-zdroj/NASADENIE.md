# STOP. STOP. STOP. reset – codeshiftmethod.com/reset/

Statická verzia appky (bez Node servera a bez Manusa). Beží na Websupporte v priečinku `/codeshiftmethod.com/web/reset/`.

- Build: `pnpm install && npx vite build -c vite.static.config.ts` → výstup v `dist/reset/` (skopíruj do `reset/` v koreni repozitára a nahraj na Websupport).
- Platba Vypni hlavu: živý Stripe odkaz `https://buy.stripe.com/3cIaER4mN7vW7yubXYaR209` (ten istý ako na codeshiftmethod.com/vypni-hlavu). Doručenie kurzu rieši existujúci kurz na webe (presmerovanie po zaplatení v Stripe).
- 1. deň zdarma: `https://codeshiftmethod.com/vypni-hlavu#den1`.
- Texty vo všetkých 4 jazykoch: `client/src/pages/Home.tsx` (objekt `words`).
- Serverová časť z Manusa (`server/`, `drizzle/`, testovací Stripe checkout) sa v statickej verzii nepoužíva; ostáva tu pre prípadné budúce prepojenie s THE THOUGHT MARKETPLACE.
