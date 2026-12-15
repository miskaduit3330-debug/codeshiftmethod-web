import { randomUUID } from "node:crypto";
import type { Express, Request, Response } from "express";
import Stripe from "stripe";
import { eq } from "drizzle-orm";
import { getDb } from "../db";
import { paymentOrders, processedStripeEvents } from "../../drizzle/schema";
import { getProduct, formatProductPrice } from "./catalog";

const locales = new Set(["sk", "cs", "en", "de"]);
export function isTestStripeKey(key: unknown): key is string {
  return typeof key === "string" && key.startsWith("sk_test_");
}
function stripeClient() {
  const key = process.env.STRIPE_SECRET_KEY;
  if (!isTestStripeKey(key)) throw new Error("stripe_test_configuration_required");
  return new Stripe(key);
}
function isDuplicate(error: unknown) {
  let e: unknown = error;
  for (let i = 0; i < 4 && e && typeof e === "object"; i++) {
    const x = e as { code?: unknown; errno?: unknown; cause?: unknown };
    if (x.code === "ER_DUP_ENTRY" || x.errno === 1062) return true;
    e = x.cause;
  }
  return false;
}
function originFromRequest(req: Request) {
  const origin = req.get("origin");
  if (!origin) return undefined;
  try {
    const parsed = new URL(origin);
    if (parsed.protocol !== "https:" && parsed.hostname !== "localhost" && parsed.hostname !== "127.0.0.1") return undefined;
    return parsed.origin;
  } catch { return undefined; }
}

export function registerPaymentRoutes(app: Express) {
  app.get("/api/payments/catalog", (_req, res) => {
    try {
      const product = getProduct("vypni-hlavu-14d")!;
      res.json({ items: [{ id: product.id, name: product.name, amount: product.amount, currency: product.currency, fulfillmentStatus: "pending", priceByLocale: Object.fromEntries([...locales].map(locale => [locale, formatProductPrice(product, locale)])) }], mode: "test" });
    } catch { res.status(503).json({ error: "checkout_unavailable" }); }
  });

  app.post("/api/payments/checkout", async (req, res) => {
    const product = getProduct(req.body?.productId);
    const locale = typeof req.body?.locale === "string" && locales.has(req.body.locale) ? req.body.locale : "sk";
    const origin = originFromRequest(req);
    if (!product || !origin) return res.status(400).json({ error: "invalid_checkout_request" });
    let db;
    try { db = await getDb(); } catch { db = null; }
    if (!db) return res.status(503).json({ error: "order_storage_unavailable" });
    try {
      const stripe = stripeClient();
      const orderReference = randomUUID();
      const session = await stripe.checkout.sessions.create({
        mode: "payment",
        allow_promotion_codes: true,
        line_items: [{ price_data: { currency: product.currency, unit_amount: product.amount, product_data: { name: product.name } }, quantity: 1 }],
        metadata: { orderReference, productId: product.id, locale },
        payment_intent_data: { metadata: { orderReference, productId: product.id } },
        success_url: `${origin}/purchase/success?session_id={CHECKOUT_SESSION_ID}`,
        cancel_url: `${origin}/purchase/cancel`,
        locale: locale as Stripe.Checkout.SessionCreateParams.Locale,
      });
      if (!session.url) return res.status(502).json({ error: "checkout_session_missing_url" });
      await db.insert(paymentOrders).values({
        orderReference,
        checkoutSessionId: session.id,
        productId: product.id,
        amount: product.amount,
        currency: product.currency,
        paymentStatus: "pending",
        fulfillmentStatus: "pending",
      });
      return res.json({ url: session.url, sessionId: session.id, mode: "test" });
    } catch (error) {
      console.error("[Payments] checkout failed", error instanceof Error ? error.message : "unknown");
      return res.status(502).json({ error: "checkout_creation_failed" });
    }
  });

  app.get("/api/payments/session/:sessionId", async (req, res) => {
    if (!/^cs_test_[A-Za-z0-9_]+$/.test(req.params.sessionId)) return res.status(400).json({ error: "invalid_session" });
    const db = await getDb();
    if (!db) return res.status(503).json({ error: "order_storage_unavailable" });
    try {
      const rows = await db.select({ paymentStatus: paymentOrders.paymentStatus, fulfillmentStatus: paymentOrders.fulfillmentStatus, productId: paymentOrders.productId }).from(paymentOrders).where(eq(paymentOrders.checkoutSessionId, req.params.sessionId)).limit(1);
      if (!rows.length) return res.status(404).json({ error: "order_not_found" });
      return res.json(rows[0]);
    } catch {
      return res.status(503).json({ error: "order_lookup_failed" });
    }
  });

  app.post("/api/stripe/webhook", async (req: Request, res: Response) => {
    const signature = req.get("stripe-signature");
    const webhookSecret = process.env.STRIPE_WEBHOOK_SECRET;
    if (!signature || !webhookSecret || !Buffer.isBuffer(req.body)) return res.status(400).send("invalid webhook request");
    let event: Stripe.Event;
    try { event = stripeClient().webhooks.constructEvent(req.body, signature, webhookSecret); }
    catch { return res.status(400).send("invalid signature"); }
    const db = await getDb();
    if (!db) return res.status(503).send("order storage unavailable");
    try {
      await db.transaction(async tx => {
        await tx.insert(processedStripeEvents).values({ eventId: event.id, eventType: event.type });
        if (event.type === "checkout.session.completed") {
          const session = event.data.object as Stripe.Checkout.Session;
          const product = getProduct(session.metadata?.productId);
          const reference = session.metadata?.orderReference;
          if (product && reference && session.payment_status === "paid" &&
              session.amount_subtotal === product.amount &&
              typeof session.amount_total === "number" && session.amount_total <= product.amount &&
              session.currency === product.currency) {
            await tx.insert(paymentOrders).values({
              orderReference: reference,
              checkoutSessionId: session.id,
              paymentIntentId: typeof session.payment_intent === "string" ? session.payment_intent : null,
              productId: product.id,
              customerEmail: session.customer_details?.email ?? session.customer_email ?? null,
              amount: session.amount_total ?? product.amount,
              currency: session.currency ?? product.currency,
              paymentStatus: "paid",
              fulfillmentStatus: "pending",
            }).onDuplicateKeyUpdate({ set: { paymentIntentId: typeof session.payment_intent === "string" ? session.payment_intent : null, customerEmail: session.customer_details?.email ?? session.customer_email ?? null, paymentStatus: "paid", fulfillmentStatus: "pending" } });
          }
        } else if (event.type === "payment_intent.payment_failed") {
          const intent = event.data.object as Stripe.PaymentIntent;
          const reference = intent.metadata?.orderReference;
          if (reference) await tx.update(paymentOrders).set({ paymentIntentId: intent.id, paymentStatus: "failed" }).where(eq(paymentOrders.orderReference, reference));
        } else if (event.type === "payment_intent.succeeded") {
          const intent = event.data.object as Stripe.PaymentIntent;
          const reference = intent.metadata?.orderReference;
          if (reference) await tx.update(paymentOrders).set({ paymentIntentId: intent.id, paymentStatus: "paid", fulfillmentStatus: "pending" }).where(eq(paymentOrders.orderReference, reference));
        }
      });
      return res.json({ received: true });
    } catch (error) {
      if (isDuplicate(error)) return res.json({ received: true, duplicate: true });
      console.error("[Payments] webhook processing failed", error instanceof Error ? error.message : "unknown");
      return res.status(500).send("webhook processing failed");
    }
  });
}
