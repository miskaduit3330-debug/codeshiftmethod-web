# Architecture — STOP. STOP. STOP.

## Product and current implementation

STOP. STOP. STOP. is Code Shift Method’s interactive entry point, with the supporting line “Pause. Notice. Shift.” localized for Slovak, Czech, English and German. The existing responsive React/Vite application and Express/tRPC/Drizzle managed project remain in place. The locale dictionary and Reset experience stay within this app; no Marketplace site or duplicate customer/payment platform is being built here.

Slovak is the first-visit default; a visitor’s explicit selection is remembered. Switching locale updates the current view without navigation or clearing the in-progress category, step, or entered answers. Page language and SEO title/description follow the selected locale. The signature name STOP. STOP. STOP. remains unchanged in every locale.

Reset answers live only in component memory. They are not persisted, or sent to analytics or advertising. A share card is optional and excludes answer text unless the visitor deliberately opts in. The current recommendation mechanism points to another Reset; marketplace product recommendations are not fabricated or represented as connected.

## Shared Code Shift ecosystem target architecture

Treat STOP. STOP. STOP., The Thought Marketplace and Vypni hlavu as products in one Code Shift Method ecosystem, not separate customer systems. The target shared services should be owned once, exposed through versioned interfaces and reused by all product surfaces:

| Shared capability | Target ownership and safe boundary |
| --- | --- |
| Customer identity | One canonical identity/consent service when accounts become necessary. This public Reset stays account-free. Never create a second Marketplace-specific customer identity database without a defined migration/ownership need. |
| Product catalog | One canonical registry with stable product IDs, owner-managed availability, locale-specific descriptions/prices and destination URLs. Offers in the Reset should reference catalog IDs rather than copy Marketplace commerce data. |
| Language content | Keep one shared locale-keyed content schema or package with a required-key completeness check for `sk`, `cs`, `en`, and `de`; product copy remains reviewable per locale. |
| Analytics | One event taxonomy and reporting pipeline for consent-compliant aggregate events (entry, category, completion, offer view, checkout start, confirmed purchase). Never include free-text Reset answers or share content. Separate test from production data. |
| Purchase history and entitlements | One canonical order/entitlement ledger, sourced from verified payment events and accessible to authorized product experiences. This app now has a minimal order/event ledger and test Checkout code, but no customer-facing purchase history or entitlement service. |
| Administration | One authorized catalog/localization/analytics admin surface where practical; strong role separation and audit trail. Do not expose owner reports on a public route. |
| Cross-product journeys | Stable internal product IDs and approved deep links so Marketplace can link to this app and a relevant Marketplace offer can link back; provide fallbacks when Marketplace is unavailable. Keep Code Shift visual tokens shared. |

### What changes now

The public brand and metadata are renamed; the existing content, pages, Reset flow, route structure, language dictionary and privacy boundaries remain. The project now has a platform-managed Stripe sandbox and application-side test Checkout routes, a server-side Vypni hlavu catalog, an additive order/event schema and localized return states. The external sandbox flow has not been end-to-end verified. Fulfillment remains pending. This document records the shared service boundaries and integration contracts as preparation. It does not build Marketplace, customer identity, email, course access or production analytics.

### What stays unchanged

No new Marketplace is created. The current React, Express/tRPC and Drizzle/MySQL foundation remains. The current free, anonymous Reset flow continues to work without accounts. Existing answers remain transient; no identity is introduced merely to enable future cross-product reporting. The €29 Vypni hlavu offer can start test Checkout only after the new migration is applied in the target database. No live payment, customer identity, customer purchase history, refund handling, email delivery or course entitlement is implemented. Successful payments must retain fulfillment status `pending` until the real delivery platform confirms access.

### Dependencies before integration

The Marketplace owner must provide its stable product IDs, catalog/API or deep-link contract, localization ownership, identity/SSO decision, verified purchase/entitlement interface, analytics governance, administrator roles, production domain and incident/support owner. The business must decide consent/legal basis, data retention, deletion/export, currency/tax/refund policy, product fulfillment and Marketplace revenue attribution. Choose a payment provider only after these requirements are settled and owner approval is explicit.

### Risks and potential cost

Shared identity, purchase history and analytics increase privacy impact and breach scope. Cross-product account matching can merge identities or expose another person’s data if ownership, consent and authorization are unclear. Stale catalog/pricing caches, duplicated tracking, mismatched entitlements, locale gaps and Marketplace outages can break conversion or access. Central services can become single points of failure; versioning, observability and fallback behavior will be needed. No added paid service or integration was enabled for this preparation. Any incremental hosting, database, identity, payment or analytics charges remain unknown until service/provider and traffic needs are selected.

## Platform and launch status

Managed server/database and Stripe sandbox integration are enabled in the Webdev project. Product-specific order tables and Stripe routes are present in source; the additive migration was applied successfully to an isolated empty database but not to the shared project database. Customer identity, customer-facing purchase history, email service, course entitlement/delivery, refunds, Marketplace connection and live billing are not implemented. Preview interaction counts are browser-local demo data only. Legal/privacy copy is draft and needs qualified review. See `README.md`, `requirements.md` and `handover-claude.md` for setup and remaining release work.

## Design direction

The chosen direction is a tactile editorial instrument: warm paper, ink navy, sky-blue action accents, precise type, dimensional RESET control and restrained signal rings. The editorial layout stays asymmetric and mobile-first. Actions are reversible; motion respects reduced-motion preferences. Keep the STOP. STOP. STOP. wordmark legible with or without the circular mark. Brand voice is precise, warm and non-prescriptive: “Pause. Notice. Shift.” and “You don’t have to solve everything in this moment.”
