# Requirements and MVP scope

Historical MVP v1.7 rules retained below; active UI is now Next.js, not the static storefront described in the old scope. UI01–UI14 and Tier 1 are source-implemented, not live accepted.

## Product goal

A demonstrable grocery e-commerce assistant that lets a customer browse a real product catalog, maintain a cart, place a cash-on-delivery order, follow that order, and receive genuinely catalog-grounded AI shopping help. Managers perform the basic catalog, inventory and order actions needed to support that journey. An MVP is **not** a complete retail operations suite.

## Core user stories

1. As a customer, I can register/sign in, browse categories and products, open product details, choose a variant and save a quantity in my cart.
2. As a customer, I see up-to-date BDT prices and warnings for inactive or unavailable products.
3. As a customer, I can select my own serviceable address and submit an idempotent COD checkout.
4. As a customer, I can view only my own order history/details and cancel an order while it is pending.
5. As a manager, I can confirm an order, prepare it, dispatch it and mark delivery after explicitly confirming COD cash collection.
6. As a customer, I can ask the assistant for product suggestions, product information and the current status of **my** orders.
7. As an operator, I can stand up the demo with documented configuration and prove core security and transaction behavior.

## Must ship

- Existing authentication and customer account, saved address and coverage foundations.
- Product/category catalog, variants, product image retrieval and essential manager maintenance.
- Cart CRUD and quote, server-side prices, quantity/stock validation.
- COD checkout, durable retry safety and transactional stock allocation.
- Customer-owned order history/details, pending-only cancellation, manager fulfillment progression, FEFO consumption/release and stale pending COD expiry.
- Basic delivery/tracking using the existing zone and order-status history; no slots or route optimization.
- Customer AI recommendations/FAQs/own-order lookup with authorization and fail-safe behavior.
- Minimal customer and manager UI. The active storefront is `web/`, with separate customer and manager routes. The older UI is archived for rollback.
- Meaningful automated tests and at least one disposable PostgreSQL-backed end-to-end acceptance pass before release.

## Explicit exclusions

- Payment gateway, online collections, chargebacks, full refunds and payment reconciliation (MVP: cash on delivery only; cash collection is explicitly acknowledged by a manager at delivery).
- Coupon/discount engine and coupon CRUD (Phase 10 Part 1 schemas remain as historical contracts, not working features).
- Delivery slots, driver routes, warehouse optimization and SLA scheduling.
- Support ticketing/knowledge-base administration beyond small approved/static FAQ content for customer AI.
- Manager AI assistant, autonomous write tools, approval queues and sophisticated management analytics.
- Retail enterprise integrations, high-scale performance targets, production migration of all legacy MySQL data.

## Release gates

- Never infer ownership from browser-selected user ID or writable JWT claims; session-backed principal only.
- Product, quantity, stock and delivery totals validated server-side at checkout.
- Rollback on order/inventory failures; replay-resistant checkout; no duplicate order on retry.
- Confirmation consumes FEFO holds exactly once; cancellation/expiry releases holds without fictitious physical stock restoration.
- Delivered COD orders are marked paid only after explicit manager cash-collection confirmation.
- Refuse checkout for unsupported delivery or unavailable stock; no assumptions about unconfigured zones. Delivery fee is calculated from the active configured zone under lock and stored in the order snapshot; later fee changes must not mutate existing orders. Tracking is owner-scoped and exposes only order status events.
- AI suggestions are informational; the system is authoritative for prices, inventory and order status. Part 06 uses active catalog and published FAQ records, and order lookups are scoped to the authenticated customer. The optional external provider is disabled by default; deterministic grounded fallback works without it. The assistant has no write-capable commerce tools. Conversation history, prompt-injection/output validation and cost/abuse controls are implemented in Part 07.
- No secrets, other customers' records, internal file-storage keys or staff-only data in customer responses.
- All critical API tests pass, live PostgreSQL locking/migration tests run, and at least one browser checkout is demonstrated. If any gate remains open, report the MVP as **not yet release accepted**.


## Current UI refinements

Purchase intent restored after login without automatically adding items; inline checkout address editor and fresh quote; customer order tracking and cancellation reconciliation; read-only assistant conversation workspace; manager catalog, inventory, order and delivery screens. Backend-only security endpoints are not proof of equivalent frontend routes. No seeds or new scope.
