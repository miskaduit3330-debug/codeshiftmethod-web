# STOP. STOP. STOP. — complete project handover for Claude

**Handover state:** source and project documentation are included in the archive. The brand and content work is present. Stripe test-mode plumbing has been added but the external payment journeys have not been verified. Vypni hlavu access, delivery URL and purchase email are not configured. The project is not ready for live sales or publication.

## 1. How to continue safely

Work from the existing project rather than rebuilding it. Read this file and `README.md` first, then inspect `requirements.md`, `architecture.md`, `drizzle/schema.ts`, `server/payments/`, and `client/src/pages/Home.tsx`. Keep changes in this source tree. Do not invent missing account identities, payment provider settings, delivery URLs, email integrations, legal data or product details.

The owner explicitly authorizes Stripe testing only. Never switch to live keys, take real payments, publish to a live URL, activate subscriptions or grant course access before fulfillment is configured and the owner approves the next release.

## 2. Source and project structure

The ZIP contains the source project, documentation, assets, generated Drizzle migration metadata, `package.json`, `pnpm-lock.yaml`, tests and blank `.env.example`. It excludes `.git`, installed dependencies, build output, real `.env` files, logs and secrets. Install with `pnpm install`.

Key paths:

- `client/src/pages/Home.tsx`: complete localized app copy, navigation, Reset flow, recommendations, pricing and purchase-return states.
- `client/src/pages/home.css`: responsive layouts, colors, interactions and mobile styling.
- `client/index.html`: document title and metadata.
- `client/public/manus-routes.json`: known client routes.
- `server/_core/index.ts`: Express registration; webhook raw-body parser is placed before global JSON parsing.
- `server/payments/catalog.ts`: server-owned Vypni hlavu product catalog and €29 EUR amount.
- `server/payments/routes.ts`: test-only Checkout creation, status lookup and signed webhook handling.
- `server/payments/catalog.test.ts`: catalog and test-mode guard tests.
- `drizzle/schema.ts`: inherited users table, payment-order table and processed Stripe event IDs.
- `drizzle/0001_payment_orders.sql`: additive order/event migration generated from the schema.
- `architecture.md`: app boundaries and shared Code Shift ecosystem direction.
- `requirements.md`: product requirements.
- `launch-plan.md`: existing proposed launch/growth plan.
- `handover-audit.md` and `cloud-stripe-brief-sk.md`: historical pre-implementation materials. The current handover and README take precedence.

Design is an editorial, warm-paper/ink-navy experience with a blue Reset control and restrained rings. Existing CSS uses standard web fonts/system fallbacks; there is no delivered logo/image asset directory beyond the existing app code and route support files. Use the current design rather than redesigning the product.

## 3. Content and languages

The four complete content dictionaries currently live in `Home.tsx` under `words`: `sk`, `cs`, `en`, `de`. The signature brand stays **STOP. STOP. STOP.** The supporting tagline is localized. The product has eight Reset categories: overthinking, emotional overwhelm, relationships, fear, decisions, self-doubt, chaos and catastrophizing. Each has descriptions, two prompts, perspective shifts, suggested actions and a recommendation mapping. Results, sharing, privacy/terms/contact, offer, purchase return and navigation copy are in the same dictionaries or adjacent payment dictionaries.

The first visit selects Slovak; explicit locale choice is saved in browser localStorage. An earlier preview check confirmed the default, visible flags and a category-to-English switch. There has not been a full customer journey in each language. Native Slovak/Czech/German editorial review and checking every payment/legal/error string remain necessary.

## 4. Current Stripe test integration

The Manus/Webdev project has a platform-managed Stripe sandbox integration. Test credentials are injected through the managed environment and are not in the ZIP. This integration does not mean the checkout application is complete. The new app code uses the Stripe Node SDK and rejects a secret key unless it starts with the test prefix. It creates a Checkout Session on the server using the server-side catalog, listens at `POST /api/stripe/webhook`, verifies the raw request body signature, records supported events and keeps fulfillment pending. The frontend displays localized price from `/api/payments/catalog` and offers success/cancel return pages.

The code currently records pending checkout attempts and paid/failure event states. Processed Stripe event IDs are unique for idempotency. It stores product/session/payment-intent identifiers, customer email, amount/currency and statuses; it does not store card data or raw webhook payloads. The session-status endpoint discloses only limited state to the holder of an unguessable Stripe Checkout session ID. There is no authenticated customer history view.

The Stripe product name and amount are maintained in the server module at €29 EUR. Checkout currently constructs `price_data` server-side. No live price objects or live Stripe Price IDs have been configured. The project configuration reports managed Stripe test secrets present and the preview webhook URL matching, but also reports the Stripe account as not yet claimed. Do not put the platform's claim URL or secret values in the archive. That configuration is not proof that application webhook handling works.

### Payment code still needing implementation hardening and end-to-end verification

- The generated migration was applied successfully to an isolated empty database. Before expecting Preview order writes to work, agree and execute a reviewed migration on the managed shared DB.
- Test a real Checkout Session against the Stripe test sandbox using official Stripe test data. Verify current SDK parameters and Checkout locale behavior; document supported fallbacks.
- Test valid and invalid webhook signatures with raw HTTP bytes and event delivery through the sandbox endpoint.
- Test successful paid session, failure event, duplicate event, processing delay, cancelled return and refresh behavior. Confirm all state reads derive from server/database state rather than redirect query parameters.
- Harden amount, currency, order reference and product metadata validation on webhook fulfillment. Make transitions monotonic so delayed failure events cannot downgrade already-paid orders.
- Confirm platform webhook event subscriptions include every event used. Acknowledge supported but unhandled event types as required by the platform contract.
- Review origin/return URL allowlisting. Current route uses the browser `Origin` header for redirect URLs. For a production domain, configure a strict owner-approved origin allowlist rather than trusting arbitrary origins.
- Review rate limits and checkout abuse protection before live use.
- No customer identity/account, secure order history, refund handler, email notification, course platform adapter, gift/bundle/subscription model or entitlement service is implemented.

The final local validation run completed successfully: **118 tests passed across 7 files**, `pnpm check` passed, and `pnpm build` passed. The build reported a warning about `/api/platform/config.js` lacking a module type. The migration was successfully applied to an isolated empty database. It has not been applied to the shared project DB. No full Stripe E2E journey was run and no payment was made.

## 5. Product delivery: Vypni hlavu

The owner confirms Vypni hlavu is a real 14-day digital product, with content already available outside this web project, and a proposed price of €29. The project does not contain that course/workbook content. Its delivery platform, student identity/login, canonical URL, provisioning API and purchase confirmation email are not yet configured.

Until the real service is connected, successful test payments should display **payment confirmed in test mode; fulfillment pending**. Never display a fake lesson, empty workbook, invented URL, access granted, or an email-sent status. Do not grant access until the delivery provider confirms provisioning.

Recommended simplest secure setup: keep the course in its existing hosted course platform if it provides student accounts and an API or supported automation for enrollment. Link confirmed Stripe orders to the provider’s course ID through a server-side fulfillment adapter. Send confirmation through that platform’s supported transactional email or a selected email provider. Store only the minimum order/entitlement link required. If the product is not hosted elsewhere, choose a secure course platform before implementing delivery; do not serve private content as a public static URL.

## 6. Exact owner inputs needed

1. Course platform name and account/workspace, canonical Vypni hlavu course/product ID, and approved method for creating a student/enrollment.
2. Actual learner-facing URL, once produced by that platform. Do not paste temporary signed URLs into source.
3. The existing Code Shift customer identity system or an explicit decision about the account provider. Do not build a second identity system without approval.
4. Email provider and approved sender domain/address. Add provider credentials only through a protected secret/configuration workflow, never in chat or project files.
5. Stripe sandbox account/dashboard claim and webhook-event setup if an authorized Stripe test journey is to be completed outside the currently managed integration. Do not provide secret values in chat or source files.
6. Legal business name/address, customer-support address, refund terms, tax/VAT registration and permitted sales regions/currencies.
7. Confirm €29 EUR and whether discount codes should be allowed; exact policy is currently undefined.
8. Production domain and permitted origins before configuring live Checkout return URLs.

## 7. Installation and verification

From project root:

```bash
pnpm install
pnpm test
pnpm check
pnpm build
```

For isolated migration tests, use the project's `manus-webdev-test` flow with an empty database and the migration setup command. Do not run test orders or destructive database changes against the shared managed development/production database. The current development server command is `pnpm dev`; Webdev Preview listens on port 3000.

Never include a populated `.env` in a handoff. `.env.example` contains blank values. Stripe sandbox credentials are controlled by the Manus project integration and need not be manually copied to Claude. If another execution environment cannot access that protected integration, Claude must stop and request owner configuration through a secure UI.

## 8. Marketplace and Code Shift ecosystem

Treat STOP. STOP. STOP., THE THOUGHT MARKETPLACE and Vypni hlavu as one Code Shift Method ecosystem. Reuse a canonical identity/consent service, catalog, price definitions, language keys, analytics taxonomy, order/entitlement ledger, design tokens and authorized administration where owner-supplied interfaces exist. Keep free-text Reset answers out of analytics and purchase systems. Use stable product IDs and versioned APIs. Marketplace should link directly to this experience; Reset recommendations can later link to Marketplace catalog products.

The Marketplace is not implemented or connected. Do not create duplicate customer/payment infrastructure, infer Marketplace IDs or place speculative cross-product links. Await its approved API/deep-link contract, identity model, consent rules, catalog ownership, purchase verification and administration roles. Review privacy, access control, data retention, outage fallbacks and incremental hosting/provider cost before integration.

## 9. Release gates

This codebase is a continuation-ready development package, not a production launch approval. Before publishing or accepting live payments, complete the Stripe test journeys; verify idempotent order recording; configure course fulfillment, customer authentication and transactional email; apply migrations safely; localize and review every user-facing state; finalize legal/refund/tax/business information; complete accessibility/security/performance and mobile tests; configure monitoring, backups, origin allowlists and domain; and obtain explicit owner approval to publish and later enable live Stripe credentials.
