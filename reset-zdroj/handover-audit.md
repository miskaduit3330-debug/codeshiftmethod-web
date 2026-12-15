# STOP. STOP. STOP. — historical pre-Stripe audit

**This earlier audit predates Stripe sandbox provisioning and the application-side test Checkout edits.** Do not use its payment implementation status as current. The latest project facts, test evidence and remaining tasks are in `handover-claude.md`; that file is authoritative. The project remains unpublished and live payments are not enabled.

## What is in the handover

- `client/`: React/Vite UI, locale strings, Reset experience and styling.
- `server/`, `drizzle/`: inherited Express/tRPC/Drizzle starter and schema/migration files. There is no product-specific Reset/customer/order schema or migration.
- `client/public/manus-routes.json`: route manifest.
- `architecture.md`: current boundaries and suggested shared Code Shift services.
- `requirements.md`: product requirements.
- `README.md`: setup, current limits and launch dependencies.
- `.env.example`: blank local environment template; it contains no real credentials.
- `launch-plan.md`: existing proposed growth plan.

The application uses the existing React 19, Vite, Express, tRPC, Drizzle and managed MySQL project. Install dependencies with `pnpm install`; run the preview with `pnpm dev`; validate using `pnpm test`, `pnpm check`, and `pnpm build`. The Webdev runtime is configured for port 3000. Follow project/platform deployment configuration before any production release; this report does not authorize publication.

## Verified checks

- Automated tests: **114 passed across 6 files**.
- Typecheck: `pnpm check` passed.
- Production build: `pnpm build` passed. Vite reports that the starter `/api/platform/config.js` script is not bundled without `type="module"`; the build still completes. Review this platform-script warning before launch.
- Preview HTTP responses: `/`, `/about`, `/pricing`, `/reset`, `/experience`, `/result`, `/privacy`, `/terms`, `/contact`, `/owner`, and `/manus-routes.json` returned HTTP 200; route manifest served as JSON.
- Fresh-visitor default: cleared the preview browser locale preference and reloaded; Slovak content and four flags appeared.
- Earlier interaction check: selected a category and switched to English while on `/experience`; it stayed on the same route. The current component keeps answers and progress in React state, but preservation of typed answers through a language switch was not retested in this final pass.
- Earlier mobile/desktop visual checks reviewed the language flags and renamed experience. Tablet breakpoints and full keyboard/screen-reader behavior were not comprehensively exercised.
- Current configuration reports auto-publish off, no configured project secrets, and no Stripe integration. The `.env.example` values are blank. This is not a comprehensive external secret-scanner certification.

## Localization and user journey status

The source defines `sk`, `cs`, `en`, and `de` copy for the visible app, all eight situation categories, two prompts per category, reframes, suggested actions, recommendations, pricing/offer copy, privacy/terms/contact screens, and controls. Slovak is the first-visit default; a selected language is stored in localStorage. The STOP. STOP. STOP. brand name remains unchanged. Supporting tagline is localized.

**Do not mark four-language acceptance testing complete.** This final pass did not execute every full journey independently in all four languages, inspect every locale on every page, complete all eight category result/recommendation paths, or verify the entire share flow and browser/device matrix. Native-language editorial review by Slovak, Czech and German reviewers remains outstanding. Transactional emails do not exist and therefore have no localized copy to test.

## Privacy, safety, accessibility and integration limits

Reset answers are held in component memory. They are not saved or transmitted by the Reset flow; optional sharing excludes exact answers unless the visitor explicitly opts in. Preview event counts are browser-local demo counts, not owner analytics. The app contains draft privacy/terms copy and a draft contact email that must be verified. Obtain qualified legal/GDPR advice; determine consent/cookie requirements before adding non-essential analytics.

The experience includes a crisis-direction message and says it is not therapy/medical care. It is not a clinical service. Accessibility testing was limited: keyboard-only completion, focus order/visibility, screen-reader semantics, contrast measurements, zoom and reduced-motion behavior need a dedicated pass. Language group labels are localized but the mobile menu's `aria-label="Menu"` remains English, and language buttons use language names without localized accessible labels.

No product email, Marketplace API, SSO/shared identity, catalog, entitlement ledger, purchase history, server-backed analytics, payment provider or checkout is connected. The displayed €29 Vypni hlavu offer is informational only; no payment was taken or simulated. Managed server/database features exist at platform level, but product-specific persistence/migrations are absent. No new paid services were enabled. Future cost depends on selected providers, traffic and retention.

Before a Marketplace connection, agree stable product IDs and API/deep-link ownership, shared localization keys, identity/consent and account-linking rules, event taxonomy, verified purchase/entitlement source, admin roles, support/incident ownership, legal basis/retention, pricing/tax/refunds and fulfillment. Keep answers outside shared analytics. Prefer shared Code Shift services over duplicate per-product accounts or catalogs, with explicit versioned interfaces and fallback behavior.

## Backup and version status

A current source archive is provided alongside this report. It excludes `.git`, installed dependencies, build output, logs and real `.env` files; it includes `.env.example`. Database schema and migration files in the source are the inherited starter's, not a product-specific commerce or customer-data system.

At report time, the project is on `main` with Webdev `origin` configured and auto-publish off. The current code changes have not yet been confirmed as a saved Manus checkpoint. A Git commit/checkpoint must be saved separately; this does not publish the site. If checkpointing is not completed, the handover should state that it is a working-tree version, not a checkpoint.
