---
title: "eShop Assistant"
subtitle: "Code-level developer guide | Organized project baseline"
author: "Source-based technical documentation"
geometry: margin=0.85in
fontsize: 11pt
mainfont: "Liberation Serif"
monofont: "Liberation Mono"
---

# 1. How to read this project

This guide explains the actual implementation in `eShop_Assistant_Organized.zip`, not the original PHP system or a proposed architecture. All paths are relative to the extracted `eShop-Assistant/` directory. Function and class names are navigation anchors; selected line ranges refer to this exact snapshot. A separate source index lists every active application file and its declarations.

SmartStock is the storefront and manager workspace of eShop Assistant. The active system is a Next.js/React/TypeScript web application, a Python FastAPI API, and a PostgreSQL database accessed through SQLAlchemy. Alembic controls schema revisions. Nginx is the local Docker gateway. The backend owns authoritative business rules; the web application owns presentation, form state, and interaction with the API.

```text
Browser -> Next.js page / React component
        -> API client -> FastAPI endpoint
        -> service -> repository / Unit of Work
        -> SQLAlchemy -> PostgreSQL
        <- response schema <- HTTP JSON <- UI state
```

There are two important variations. Public catalog pages can fetch data directly from the API on the Next.js server before rendering HTML. Browser-side authenticated operations use relative `/api/v1/...` URLs. In the Docker configuration, Nginx proxies those requests directly to FastAPI; in Next.js development the rewrite in `web/next.config.ts` forwards them to the configured upstream.

| Directory | What you edit here |
|---|---|
| `web/src/app/` | URL routes, page composition and layouts |
| `web/src/components/` | React forms, tables, buttons and panels |
| `web/src/lib/` | API clients, contracts, session and state helpers |
| `web/src/styles/` | Shared CSS and design tokens |
| `backend/app/api/v1/` | HTTP routes and response handling |
| `backend/app/services/` | Business rules and transactions |
| `backend/app/repositories/` | Database queries and persistence |
| `backend/app/models/` | ORM tables, fields, relationships |
| `backend/app/schemas/` | Pydantic input/output contracts |
| `database/postgresql/` | SQL schema baseline and revisions |
| `backend/alembic/` | Migration history and configuration |

The directory names are not separate applications inside the backend. They organize Python modules loaded by one FastAPI process. A repository is not a separate database server. A schema is not necessarily a database table; it is a contract for Python validation or HTTP data.

# 2. Backend entry point and database access

## 2.1 Startup and routing

Open `backend/app/main.py`. Its `create_app()` factory constructs FastAPI, reads `Settings`, configures logging, enables or disables API documentation, adds request-ID and CORS middleware, registers exception handlers, and includes `api_v1_router` using the configured prefix. The final statement `app = create_app()` creates the ASGI object that Uvicorn serves. `application_lifespan()` disposes the database engine at shutdown.

`backend/app/api/v1/router.py` registers the domain routers. For example, the orders module exposes four routers for customer orders, staff orders, checkout and delivery; each is registered here. The combination of the global `/api/v1` prefix, an individual router prefix and a method decorator gives the complete URL.

`backend/app/core/config.py` defines settings and environment validation. `core/exceptions.py` converts application, validation, HTTP, SQLAlchemy and unexpected errors to HTTP responses. `middleware/request_id.py` provides a request identifier. `main.py` also adds private/no-store headers to sensitive business endpoints, including errors rejected before the endpoint executes.

## 2.2 Dependency injection: how a service is created

The endpoint does not manually open a connection. FastAPI resolves dependencies declared in its function signature. `backend/app/dependencies/services.py` builds the service objects and `get_unit_of_work()` injects the request database session into `SqlAlchemyUnitOfWork`.

For a checkout request the construction chain is:

```text
checkout_cod(..., service=Depends(...))
  get_cod_checkout_service()
    get_unit_of_work()
      get_db()
        get_session_factory()
          get_engine()
```

`backend/app/db/session.py` creates a cached SQLAlchemy engine lazily using the configured `DATABASE_URL`. `get_db()` yields a session for the request, rolls back on an uncaught exception and always closes the session. The engine is a connection-pool manager; the session is the request's database working context.

`backend/app/db/unit_of_work.py` constructs repositories with that same session: `users`, `products`, `carts`, `orders`, `inventory_writes`, `inventory_allocations`, `audit_logs`, and others. This is crucial for a use case that writes several tables together.

- `flush()` sends pending SQL and makes generated IDs available without making changes permanent.
- `commit()` finalizes the transaction. A database rejection triggers rollback.
- `rollback()` discards uncommitted changes. A context-manager exit without a committed transaction also rolls back.

Do not introduce a commit inside a repository or the reservation primitive merely because it saves a row. Checkout needs the order, stock holds, receipt and cart conversion to succeed or fail together.

## 2.3 Liveness versus readiness

`backend/app/api/v1/endpoints/health.py` implements `liveness()` and `readiness()`. The first reports whether the process is running without querying the database. The second calls `db.execute(text("SELECT 1"))`; its handled SQLAlchemy failure produces 503. Failures while creating the database dependency can occur before the handler runs. A successful `/health/live` is not evidence that SQL queries work.

# 3. Frontend architecture and API transport

## 3.1 Pages and layouts

`web/src/app/layout.tsx` imports all six CSS files and supplies the common HTML shell, metadata, Bootstrap CDN stylesheet and skip-navigation link. `(customer)` is a Next.js route group, not a URL segment. Its `layout.tsx` wraps pages in `CustomerAuthProvider` and `CustomerChrome`. The `manager/(workspace)` group contains protected manager pages; `/manager/login` is outside this workspace group.

A route such as `web/src/app/(customer)/orders/[id]/page.tsx` receives a dynamic order ID. The folder names `layout.tsx`, `page.tsx`, `loading.tsx`, `error.tsx` and `not-found.tsx` have framework-defined meanings; do not rename them for cosmetic reasons.

Pages mainly compose components. Client components marked `'use client'` can use React hooks, browser events and state. Server pages can perform server-side fetches. For instance, the products page normalizes query parameters with `route-query.ts`, calls `catalog.categories()` and `catalog.products()` using `Promise.allSettled`, and renders results, filter controls, warnings and pagination independently.

## 3.2 Shared HTTP client

Open `web/src/lib/auth/session-transport.ts`, functions `createTransport()` and `createAuthenticatedRequest()`. The first validates the request path and allowed idempotency header, sets Accept and JSON Content-Type (except staff multipart uploads), optionally adds a bearer token, then calls `fetchImpl('/api/v1'+path, ...)` with `credentials:'include'` and `cache:'no-store'`. It parses HTTP errors into `ApiError` and leaves successful JSON as `unknown` for domain-specific validators. The second handles refresh and one authentication retry while checking a local identity generation counter. It will not replay a request into a different session generation.

The files `cart-client.ts`, `checkout-client.ts`, `orders-client.ts` and manager clients accept an authenticated request function rather than creating new sessions. `shared/wire-validation.ts` contains runtime validators. TypeScript interfaces describe expected types at compilation; runtime guards check what an actual HTTP server returned. Neither replaces server-side authorization.

## 3.3 React resource and mutation state

`web/src/lib/shared/use-resource.ts` implements `useResource()`. A scope string represents identity, permission and query. A revision counter triggers reload; results from a stale scope or revision are ignored. `resource-state.ts` defines how loading, success, failure and retained results are represented. `use-mutation.ts` uses `createMutationGate()` from `mutation-gate.ts` for ordinary catalog writes; it invalidates the previous scope when the component changes. This is not a general-purpose checkout retry controller. The checkout panel deliberately keeps specialized reconciliation logic.

# 4. Authentication: trace a complete login

## 4.1 Browser to API

Start with `web/src/app/(customer)/login/page.tsx`. It renders `LoginForm` within Suspense with `AuthLoading`. The actual inputs are in `web/src/components/customer/login-form.tsx`. `LoginForm()` keeps email, password, error and busy state, and its `submit` event prevents a traditional form POST. It calls `session.login(email.trim(),password)`, clears the password and navigates to a validated return URL when successful. `safe-return.ts` validates the requested destination.

`web/src/lib/auth/auth-provider.tsx` creates a single `createCustomerSession()` instance, subscribes to snapshot changes and calls `bootstrap()` on mount. In `customer-session.ts`, the `login()` method makes a POST to `/auth/customer/login` via the common transport. `validateIdentity()` then requests `/auth/me` and verifies that the returned account is the same customer. The access token stays in a closure; the React context exposes the user, status and controller, not the token.

## 4.2 Endpoint and password verification

`backend/app/api/v1/endpoints/authentication.py`, lines 297–329: `customer_login()` validates request origin, enforces rate limits by IP and normalized email, calls the injected `LoginService.customer_login()` and builds the HTTP response. Staff login uses the staff username endpoint instead.

`backend/app/services/authentication.py` contains three responsibilities: `AuthenticationService.authenticate()` for credential checks, `LoginService._login()` for session issuance, and `RefreshService.refresh()` for rotation. `security/passwords.py` provides password hashing/verification. `security/tokens.py` creates and validates tokens. `repositories/identity.py` performs user, session and token queries.

The successful `_login()` path (lines 173–245) validates credentials and the configured customer email-verification requirement, creates a `UserSession`, stores the refresh token hash and history record, issues an access token containing user/role/session identity, adds an audit event and commits. It returns `LoginResult`. Failures roll back; expected credential or verification failures also receive authentication audit handling.

`_set_refresh_cookie()` in the endpoint writes the opaque token with `HttpOnly`, `SameSite=Lax`, an authentication API path, expiry and a Secure flag in staging/production. The token's hash is stored server-side. The access token is returned to the browser, which uses it as a bearer credential. Refresh rotation is implemented in `RefreshService`, not a browser cookie utility.

## 4.3 Permission and ownership enforcement

`backend/app/dependencies/authentication.py:get_current_principal()` extracts a bearer token and invokes `SessionService.authenticate_access_token()` (`services/sessions.py`). The latter validates the token and live persisted session. `dependencies/authorization.py:require_permissions()` checks that the role has every requested permission; `require_any_permission()` checks at least one. `security/permissions.py` declares the permission enum and role mapping for customer, support, inventory, manager and super-admin. Service-level checks add current actor and ownership restrictions.

On the web side, `manager-auth-provider.tsx`, `manager-session.ts` and `workspace-access.ts` control manager navigation and session restoration. The workspace client allows manager and super-admin roles; this is narrower than the staff login API. Hiding a manager button is not security. The API must reject unauthorized direct requests too.

## 4.4 Registration and account management

`register-form.tsx`, `verification-form.tsx` and the auth endpoint module handle registration, verification and resend. `services/registration.py` contains `CustomerRegistrationService.register()`, `resend_verification()`, `verify_email()` plus `PasswordRecoveryService`. Verification/reset token records and email outbox staging support account operations. `services/email_outbox.py`, `services/email_delivery.py`, `security/email_outbox.py` and `workers/email_outbox_cli.py` handle queued email and delivery. `services/customer_profile.py` owns profile and verified email-change services; `services/customer_addresses.py` owns address CRUD and default-address selection. The existence of backend account endpoints does not imply every one has a dedicated frontend screen.

# 5. Product catalog and administration

## 5.1 Public catalog

Read `web/src/app/(customer)/products/page.tsx`, `web/src/lib/catalog/catalog-server.ts` and `catalog-client.ts`. `catalog-server.ts` constructs a catalog client using the resolved internal API origin. The list page uses it for categories and product results; `ProductTile`, `CatalogToolbar` and `Pagination` display them. The `[slug]` page retrieves product detail and renders `product-detail-interactive.tsx` and `add-to-cart.tsx` for variant selection and purchasing.

`backend/app/api/v1/endpoints/catalog.py` exposes `/categories`, `/categories/{slug}`, `/products`, `/products/{slug}` under `/api/v1`. `list_products()` passes filters to `CatalogService.list_products()` in `services/catalog.py`. The service uses `ProductRepository` and `CategoryRepository` from `repositories/catalog.py`. The endpoint assembles public response schemas in `schemas/catalog.py`, including availability data. Public listing rules require active products with active variants; quantity availability is distinct from whether the product is published.

## 5.2 Manager catalog writes

The manager routes `/manager/categories`, `/manager/products` and `/manager/products/[id]` render `category-admin.tsx`, `product-admin.tsx` and `product-details.tsx`, respectively. Product detail uses product fields, variants and images. `web/src/lib/manager/catalog-admin-client.ts` wraps these requests and checks their responses.

The backend splits HTTP endpoints across `catalog_admin_categories.py`, `catalog_admin_products.py`, `catalog_admin_variants.py` and `catalog_admin_images.py`. The actual rules are in `services/catalog_admin.py` (`CategoryAdministrationService`, `ProductAdministrationService`) and `services/catalog_admin_media.py` (`VariantAdministrationService`, `ProductImageAdministrationService`). `schemas/catalog_admin.py` defines admin payloads and responses. Category edits validate ancestor/cycle rules; product publishing checks publishability; variant edits validate identifiers and default-variant constraints. `services/media_storage.py:validate_image()` validates uploaded image bytes and `LocalMediaStore` manages safe local storage keys. Images are files managed by the media store; database records contain metadata and references. Do not simply accept a client-supplied filesystem path.

Main tables in `models/catalog.py` include categories, products, product variants and product images. A product is the listing (e.g. rice); a variant is the purchasable SKU/package (e.g. 5 kg rice). Inventory and cart operations target variant IDs, not just product IDs.

# 6. Inventory: physical quantity, holds and movements

The inventory manager panel lives at `web/src/components/manager/inventory-panel.tsx`, with variant search in `inventory-variant-picker.tsx`. `inventory-client.ts` calls the reporting and write endpoints. `backend/app/api/v1/endpoints/inventory_reporting.py` is the HTTP entry point for receiving stock, adjusting stock, changing batch status, availability, batches, movements, alerts and reconciliation.

`services/inventory_writes.py:InventoryWriteService` implements `receive()`, `adjust()` and `change_status()`. The write operations coordinate permission checks, database locks, stock validation, movements and audits; receipt/adjustment requests have idempotency support. `repositories/inventory.py` contains `InventoryWriteRepository` and `InventoryAllocationRepository`; `repositories/inventory_reporting.py` supplies reporting queries. `services/inventory_reporting.py` constructs read results, and `inventory_common.py` contains shared inventory rules.

`models/inventory.py` defines `InventoryBatch`, `InventoryMovement`, `OrderItemBatch`, `InventoryReservation`, `InventoryOperationRequest`. A batch tracks a quantity of a specific variant; movement records explain stock changes; a reservation holds quantity for an order item; an order-item batch associates consumed stock with an order line. The inventory availability view is mapped in `models/views.py`.

`services/inventory_reservations.py:InventoryReservationService.reserve()` (lines 101–161) allocates sellable batch quantities using FEFO (first expiry, first out). `consume_order_item()` (173–219) finalizes holds on confirmation; `release_order_item()` and `expire_order_item()` close them without a physical-stock deduction for pending orders. These are inventory primitives, called within the owning order transaction, not independent checkout commits.

Example: suppose a batch contains 10 units and an order reserves 3. Physical stock remains 10; available stock becomes 7 (assuming no other holds or exclusions). Confirming the order consumes the 3, leaving physical stock 7. Cancelling while pending releases the hold, restoring availability to 10. Actual eligibility also depends on batch status, expiry and variant rules.

# 7. Cart, delivery and checkout: the most important workflow

## 7.1 Add to cart and addresses

`add-to-cart.tsx` calls the cart client after customer-session checks. `cart-panel.tsx` handles cart presentation and quantity changes. `web/src/lib/cart/cart-client.ts` translates cart operations into API requests and validates server results.

`backend/app/api/v1/endpoints/customer_cart.py` exposes `GET /customers/me/cart`, `GET /quote`, `GET /delivery-quote`, `PUT /items/{variant_id}` and delete operations under the cart prefix. `CustomerCartService.set_item()` validates the authenticated customer and variant and writes the cart; `_build_projection()` rebuilds the price/availability projection and blockers. `CartRepository` in `repositories/cart.py` stores/retrieves carts and their items. `models/commerce.py` defines `Cart` and `CartItem`.

`addresses-panel.tsx` and `checkout-address-editor.tsx` use address operations from `checkout-client.ts`. `backend/app/api/v1/endpoints/customer_addresses.py` calls `CustomerAddressService`, which manages addresses belonging to the principal, including the default address. `DeliveryServiceabilityResolver.check()` in `services/delivery_serviceability.py` matches configured city, area and postal-code coverage; `calculate_delivery_price()` calculates minimum-order eligibility, delivery fee and free-delivery behavior. A saved address is not automatically serviceable.

## 7.2 Frontend checkout protection

Open `web/src/components/customer/checkout-panel.tsx`, lines 78–197. It loads cart and delivery quotes, uses a quote version to reject stale responses, and checks the current identity before applying results. The `ready` condition blocks checkout on stale/misaligned quotes, missing address, pending work, unresolved attempt or unavailable storage.

`place()` (159–187) performs a fresh quote preflight, compares the displayed quote with the latest quote, stores an attempt in session storage before POST, then calls `client.checkout()`. If a response is lost after the server commits, `retry()` (188–196) uses the same key, address and note. It must not silently create another purchase. `checkout-client.ts` owns `quoteSignature()`, `checkoutQuoteMatches()`, attempt validation and the API method. The request body contains address ID and customer note, not trusted client-supplied totals.

## 7.3 Backend checkout transaction

The actual endpoint is `backend/app/api/v1/endpoints/orders.py:checkout_cod()` (205–214), POST `/api/v1/customers/me/checkout`. It injects `CODCheckoutService`, extracts the idempotency header and sends the payload plus principal to `place_order()`.

Read `backend/app/services/order_management.py:CODCheckoutService.place_order()` (447 to end of file) carefully. It performs the following in one write transaction:

1. Checks customer permission and validates the key; gets customer ID from the authenticated principal rather than payload.
2. Locks the customer; checks `CheckoutRequest` receipt by key and request hash. An exact eligible retry returns the original order; changed payload or a newer populated cart is rejected.
3. Locks the active cart and owned address; checks and locks the delivery zone, then rechecks serviceability.
4. Locks category, product and variant rows in deterministic order. Rebuilds the cart projection from current data and calculates authoritative totals with Decimal arithmetic.
5. Creates a pending, unpaid COD `Order` with address and price snapshots; flushes for IDs. Creates `OrderItem` records with SKU, quantity, unit price and other purchase snapshots.
6. Calls `InventoryReservationService.reserve()` for each line; hold expiry is 24 hours. Any allocation failure rolls the transaction back.
7. Adds initial order history, marks the cart converted, stores the checkout receipt and audit entry, flushes and commits. Returns the receipt only after commit.

```text
Order + OrderItem + InventoryReservation
+ OrderStatusHistory + CheckoutRequest
+ cart conversion + AuditLog
                 |
        ONE database commit
```

Changing the UI total cannot change the server-calculated total. Later product/zone/address edits do not rewrite the saved purchase snapshots. Online payment is not part of this active COD checkout flow.

# 8. Order lifecycle and delivery management

`orders-panel.tsx` and `order-detail-panel.tsx` use `web/src/lib/orders/orders-client.ts` for customer history, details, tracking and cancellation. Manager equivalents are `manager-orders-panel.tsx`, `manager-order-detail.tsx` and `manager-delivery-panel.tsx`, using `order-delivery-client.ts`. `orders.py` defines customer, admin and delivery routers. `CustomerOrderService.get_order()` and `list_orders()` restrict customer reads to owned orders; `OrderRepository` implements the associated queries.

`OrderManagementService.transition_manager_order()` (245–321 in `services/order_management.py`) checks permission, locks the order, validates the requested transition, updates inventory or payment when appropriate, writes status history and audit, and commits. The `_MANAGER_TRANSITIONS` mapping defines the path:

```text
pending -> confirmed -> processing -> packed
        -> out_for_delivery -> delivered

pending -> cancelled (separate cancellation path)
```

Confirmation consumes held stock, while expired reservations cause pending-order cancellation rather than normal confirmation. Only pending orders are cancellable in this MVP. Delivery completion requires explicit COD cash collection; the service records paid amount and a `PaymentTransaction`. The delivery desk is restricted to dispatch and delivery completion through `transition_delivery_order()`. `workers/inventory_reservation_expiry_cli.py` supports expiry processing. A background CLI existing in source does not mean the Compose stack automatically schedules it.

# 9. AI shopping assistant

`web/src/app/(customer)/assistant/page.tsx` opens the assistant panel. `assistant-panel.tsx`, `assistant-composer.tsx` and `assistant-history.tsx` manage input, responses and conversation navigation. `web/src/lib/assistant/assistant-client.ts` defines the contracts and requests for messages and conversation operations.

`backend/app/api/v1/endpoints/customer_assistant.py:send_customer_assistant_message()` receives POST `/api/v1/customers/me/assistant/message`, requires `CUSTOMER_ASSISTANT_USE` and calls `CustomerAssistantService.reply()` in `services/customer_assistant.py` (364–547).

The service validates conversation ownership, consumes persisted hourly/daily quota, and commits the usage counter separately. It creates or locks a conversation, uses bounded prior messages, identifies the intent with `_intent_for()`, and retrieves authorized data. `_find_products()` uses the catalog, FAQ queries use published `KnowledgeArticle` rows, and `_find_owned_order()` retrieves only the current customer's order. `_redact_sensitive_text()` sanitizes stored/transmitted context; `_is_prompt_injection()` detects certain patterns. `OpenAICompatibleProvider.generate()` optionally sends a Chat Completions request with bounded application context. `_safe_provider_answer()` checks the returned answer; `_fallback_answer()` provides a local grounded alternative. Conversation messages and run telemetry are persisted through `CustomerAssistantRepository` and `AIRun`.

This is retrieval-grounded assistance with an optional text generator, not an autonomous purchasing agent. The language model cannot invoke tools or directly mutate commerce records. Pattern checks and response validation reduce risk but are not proof that every adversarial prompt is blocked. Provider connectivity and quality need separate live testing.

# 10. Database and deployment: what runs where

## 10.1 Models, schemas and migrations

The models map rows to Python objects. The repositories read or write those objects. Pydantic schemas describe the allowed HTTP shapes and validate fields. For example `Order` in `models/commerce.py` is a persisted entity, whereas `CODCheckoutRequest` and `CODCheckoutResponse` in `schemas/orders.py` define HTTP contracts. Never expose the ORM entity automatically if its fields include internal or sensitive data.

| Model module | Representative entities |
|---|---|
| `identity.py` | User, UserSession, verification/reset tokens, invitations, rate limits |
| `catalog.py` | Category, Product, ProductVariant, ProductImage |
| `commerce.py` | Cart, CartItem, Order, OrderItem, CheckoutRequest, PaymentTransaction |
| `inventory.py` | InventoryBatch, InventoryMovement, InventoryReservation |
| `delivery.py` | CustomerAddress, DeliveryZone, DeliveryZoneCoverage |
| `ai.py` | KnowledgeArticle, AIConversation, AIConversationMessage, CustomerAIUsage |
| `email_outbox.py` | Queued email persistence |
| `audit.py` | Audit records |

Database definitions live in `database/postgresql/001_initial_schema.sql` through `014_mvp_customer_ai_conversations.sql`, and revisions in `backend/alembic/versions/` through `0012_customer_ai_conversations.py`. Historical numeric names are deliberate migration identities, not arbitrary clutter. Changing a model alone does not migrate an existing database. Review the model, SQL baseline/migration and validation scripts together; never bootstrap a populated database. Some modeled entities are broader than currently exposed MVP workflows.

## 10.2 Runtime layout

`deploy/local/compose.yaml` declares four services: `db` (PostgreSQL 16), `api` (FastAPI on 8000), `frontend` (Next.js on 3000), and `gateway` (Nginx on 8080). The database and media directories use named volumes. The gateway binds to loopback; the other services have no published host port in this Compose file. `Dockerfile.gateway` installs `nginx.next.conf`, not the older `nginx.conf`. Its `/api/` and `/media/` locations proxy to FastAPI, and `/` proxies to Next.js. Compatibility routes handle certain old URLs. The frontend server reads `API_INTERNAL_ORIGIN=http://api:8000` in Compose; browser code uses same-origin relative URLs.

Backend settings use environment variables; the database URL and token/provider secrets are server configuration, not values placed in browser bundles. Compose waits for DB health, API readiness and frontend health in that order. See `docs/DEVELOPMENT.md` and `deploy/local/README.md` for exact environment preparation. `legacy/source.zip` is the rollback archive and is not the active frontend.

# 11. How to modify or debug the project

For a change to visual appearance, start with the relevant route and component, then its CSS class in `web/src/styles/`. For an incorrect validation or business rule, start with the endpoint and service, and review the schema and repository. For persistence problems, inspect the ORM mapping, query and migration state. For authorization problems, review both the frontend workspace/guard and the server permissions; test direct API requests, not just visible buttons.

| Task | First source files to read |
|---|---|
| Change login form | `login-form.tsx`, `auth.css` |
| Change password rules | `security/passwords.py`, `schemas/authentication.py` |
| Change catalog search | `catalog-client.ts`, `endpoints/catalog.py`, `repositories/catalog.py` |
| Change stock receipt | `inventory-panel.tsx`, `inventory_writes.py`, `inventory.py` repository |
| Change delivery fee | `delivery_serviceability.py`, `schemas/delivery.py` |
| Change checkout | `checkout-panel.tsx`, `checkout-client.ts`, `order_management.py` |
| Change order status rules | `order_management.py`, `schemas/orders.py` |
| Change assistant answers | `customer_assistant.py` service, `assistant-client.ts` |

A practical debugging order: check the browser Network tab for URL, HTTP status and response; inspect FastAPI request-ID logs; locate the endpoint decorator; follow its injected service and permission dependency; trace the repository query; check database rows and transaction rollback; then verify the relevant test. Do not log credentials, raw refresh tokens, full private payloads or secrets.

Tests are already organized by responsibility. For checkout read `backend/tests/test_cod_checkout.py` and `web/tests/checkout-controller.test.mjs`; for authentication use `test_authentication_api.py`, `test_authentication_service.py` and `auth-contract.test.mjs`; for inventory use `test_adjustment_service.py` and `inventory-workspace.test.mjs`; for assistant use `test_ai_conversations.py`, `assistant-contract.test.mjs` and `assistant-workspace.test.mjs`. Run `python scripts/acceptance/acceptance.py --stage source` from the root or `npm test` from `web/`. Full live acceptance also requires the database, installed frontend dependencies and browser environment.

# 12. Suggested code-reading sequence

Study one complete feature before reading all modules. First trace login from page to form to session to endpoint to service to identity repository to `UserSession`; then trace public catalog, cart mutation, checkout, order confirmation and finally the assistant. For each, identify the input schema, permission, database query, transaction boundary, response shape and UI update. The companion source index gives exact declaration lines for navigating the remaining files in an editor.

**Verification boundary.** This is a static source explanation of the supplied organized archive. No application code was modified, no seed data inserted, and no new runtime acceptance was performed for this guide. The archive's README records that PostgreSQL, the locked Next.js build and browser workflows remain unverified, and production is NO-GO. The guide distinguishes implemented source paths from demonstrated runtime behavior. It is a feature-oriented teaching guide rather than a line-by-line commentary on every statement; the companion index covers all active application files but is mechanical, not a substitute for reading their bodies.
