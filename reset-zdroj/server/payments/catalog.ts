export const PRODUCT_CATALOG = {
  "vypni-hlavu-14d": {
    id: "vypni-hlavu-14d",
    name: "Vypni hlavu — 14-day program",
    amount: 2900,
    currency: "eur",
    fulfillment: "pending" as const,
  },
} as const;

export type ProductId = keyof typeof PRODUCT_CATALOG;
export function getProduct(id: unknown) {
  return typeof id === "string" && id in PRODUCT_CATALOG
    ? PRODUCT_CATALOG[id as ProductId]
    : undefined;
}

export function formatProductPrice(product: (typeof PRODUCT_CATALOG)[ProductId], locale: string) {
  return new Intl.NumberFormat(locale, {
    style: "currency",
    currency: product.currency.toUpperCase(),
  }).format(product.amount / 100);
}
