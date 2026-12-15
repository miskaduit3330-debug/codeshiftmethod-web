import { describe, expect, it } from "vitest";
import { formatProductPrice, getProduct } from "./catalog";
import { isTestStripeKey } from "./routes";

describe("Vypni hlavu server catalog", () => {
  it("contains the intended €29 digital product price in euro cents", () => {
    const product = getProduct("vypni-hlavu-14d");
    expect(product).toMatchObject({ id: "vypni-hlavu-14d", amount: 2900, currency: "eur", fulfillment: "pending" });
  });

  it("rejects unknown product identifiers", () => {
    expect(getProduct("unknown-product")).toBeUndefined();
    expect(getProduct({ id: "vypni-hlavu-14d" })).toBeUndefined();
  });

  it("formats the server-owned amount for each supported locale", () => {
    const product = getProduct("vypni-hlavu-14d")!;
    for (const locale of ["sk", "cs", "en", "de"]) {
      expect(formatProductPrice(product, locale)).toContain("29");
      expect(formatProductPrice(product, locale)).toContain("€");
    }
  });
});

describe("Stripe test-mode guard", () => {
  it("accepts test secret-key prefixes and rejects live or absent keys", () => {
    expect(isTestStripeKey("sk_test_example")).toBe(true);
    expect(isTestStripeKey("sk_live_example")).toBe(false);
    expect(isTestStripeKey(undefined)).toBe(false);
    expect(isTestStripeKey(42)).toBe(false);
  });
});
