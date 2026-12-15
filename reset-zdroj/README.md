# STOP. STOP. STOP. — Code Shift Method

## Instructions for Claude

Continue this existing React/Vite + Express/tRPC + Drizzle project in place. Preserve its content and design; do not rebuild it or invent product delivery URLs, email providers, customer accounts, marketplace links or legal details. Start by reading `handover-claude.md`, `architecture.md`, `requirements.md` and `.env.example`. The package contains the complete source tree and lockfile; install with `pnpm install`.

**Do not enable live Stripe mode, take a real payment, publish the website, or grant access to the course.** Only the Stripe sandbox integration is provisioned in the Manus project. App-side Checkout and webhook code is present but has not completed a full Stripe E2E validation. Course delivery remains pending.

## Run and validate

The Webdev project uses React 19, Vite, Express, tRPC, Drizzle and a managed MySQL-compatible database. The configured development command is `pnpm dev` on port 3000. Run `pnpm check`, `pnpm test`, and `pnpm build`. Use `manus-webdev-test` with an isolated empty database to test migrations and writes; the managed development and production database are shared.

## Current functionality

The app includes the renamed STOP. STOP. STOP. brand, Slovak first-visit default, remembered locale selection, Slovak/Czech/English/German copy, eight Reset categories, transient answers, results, recommendations, share controls and informational Vypni hlavu offer. See `client/src/pages/Home.tsx` for all current user-facing copy and `client/src/pages/home.css` for responsive styling.

## Latest verified code checks

On 2026-12-15, the full suite passed: 118 tests in 7 files. `pnpm check` and `pnpm build` also passed. The production build emitted a warning that `/api/platform/config.js` could not be bundled as a non-module script; this warning did not fail the build. These checks do not validate a real Stripe Checkout or webhook journey.

The source now includes server-only Stripe test Checkout routes and a minimal order/event schema. The product catalog currently lists Vypni hlavu at €29 and the order fulfillment status remains `pending`. These payment routes have not been tested against the external Stripe sandbox, and the migration has not been applied to the shared project database. Do not describe Checkout as launch-ready.

## Payment and fulfillment limits

- The project’s Stripe sandbox is configured through protected platform environment injection. Never place secrets in this source tree.
- `STRIPE_SECRET_KEY` must be a test key; the backend rejects non-test prefixes.
- The app has no customer login, purchase-history screen, email sender, course-platform connection, refund workflow, or access-provisioning integration.
- The real 14-day product content exists outside this codebase according to the owner, but its delivery URL and customer access mechanism are not yet configured here.
- A paid test order must remain `paid` with fulfillment `pending`. It must not unlock empty/placeholder content.
- Do not publish until the owner authorizes it and launch-critical requirements are complete.

## Database

`drizzle/schema.ts` defines the inherited `users` table plus new payment order and processed webhook-event tables. `drizzle/0001_payment_orders.sql` is an additive migration that was successfully applied to an isolated empty database. It has not been applied to the shared project database; review and plan that separately before Preview order writes are expected to work. Never use the production/shared DB as an integration-test database.

## Environment

`.env.example` is a template with blank values only. Managed Stripe variables are supplied through protected project configuration and must not be added to Git or copied into chat. The production app also needs its approved public origin, customer identity, email sender, legal business details, course delivery integration and domain configuration before launch.

## Before launch

Complete Stripe sandbox E2E scenarios and webhook verification. Confirm Vypni hlavu course identity and provision access through its real platform. Configure secure customer authentication and transactional email. Apply/verify the migration using an isolated environment before a reviewed production migration. Finalize business identity, contact and refund/tax policies; have privacy/terms reviewed; complete accessibility and per-locale customer journeys; configure monitoring, backups and production domain. The current site is not a production launch approval.
