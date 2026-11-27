# Architecture

Active stack: Next.js App Router / React / TypeScript, FastAPI / SQLAlchemy, PostgreSQL / Alembic. S01 separated PHP/MySQL and the intermediate static frontend into `legacy/source.zip`; it remains a verified rollback dependency, not active application source.

```mermaid
flowchart LR
  Browser --> Gateway[Next.js / Nginx same-origin gateway]
  Gateway --> Web[Next.js customer and manager routes]
  Gateway --> API[FastAPI v1]
  Web --> API
  API --> DB[(PostgreSQL)]
  API --> Media[Private media storage]
  API --> AI[Optional AI provider]
  Workers --> DB
```

| Path | Responsibility |
|---|---|
| `web/src/app` | 21 route entrypoints, layouts and error/loading states |
| `web/src/components` | Customer, catalog, manager and shared UI |
| `web/src/lib` | Session, typed clients and domain presentation logic |
| `web/src/styles` | Six ordered CSS files; shared palette and grouped feature sections |
| `backend/app/api/v1` | HTTP router and endpoints |
| `backend/app/schemas`, `dependencies`, `security` | Validation, principals and permissions |
| `backend/app/services`, `repositories`, `models` | Domain behavior, persistence and ORM |
| `backend/app/core`, `db`, `middleware` | Configuration, database sessions, middleware |
| `backend/app/workers` | Email outbox, order-aware expiry, media cleanup |
| `backend/alembic`, `database/postgresql` | Migration revisions and SQL references |
| `deploy/local` | Candidate gateway, containers and rollback |

Browser requests use same-origin `/api/v1/`; public server components use validated upstream. Nginx forwards API/media directly to FastAPI in Compose. Access tokens are memory-only; refresh uses rotating HttpOnly cookies. Staff and customer providers are separate but share the backend refresh cookie: test in separate profiles. The API owns price, stock, ownership, COD and transitions; never invent successful outcomes or cache protected records across identities. AI remains read-only. S02 and S03 do not change these boundaries.

## S04 shared read resources

`web/src/lib/shared/use-resource.ts` provides scoped, read-only resource loading with stable refresh callbacks, cleanup guards and explicit stale-data policy. Scope includes authenticated identity, permissions where applicable, and server query. Errors and data are never presented from a different scope; 401/403/404 discard retained data. Category and manager-order directories retain their blocking-refresh policy; product and customer-order directories retain same-scope data with existing stale indicators. `use-table-filters.ts` separates draft filters, applied server filters and page changes for the category and product directories. The pure resource-state module has dependency-free tests. These helpers are intentionally not a shared cache or a mutation engine: checkout, stock ledger, order transitions and assistant recovery retain their dedicated controllers. No backend change.

### S05 module consolidation

All 25 application implementation/declaration pairs now use native `.ts` implementations with colocated types. S05B migrates the ten remaining session and API contract modules, preserving runtime validators and transport behavior. R01–R06 removed the explicit `WireValue = any` aliases. R19 consolidated the last build-configuration pair into `web/config/api-origin.ts`, retaining the same origin validation and rewrite behavior.


### S06 backend shared mechanisms

The existing domain service/repository boundaries remain intact. `app/services/authorization.py` centralizes authoritative actor reads, with explicit row-lock selection, and permission checking; category any-permission and order/delivery role checks remain at their original service boundaries. `catalog_admin.py` (since R21) shares administrative product lookup. `inventory_common.py` shares quantity and idempotency validation with the consolidated `inventory_writes.py` service. `app/api/v1/http_helpers.py` centralizes private response headers, direct peer IP parsing and catalog-style pagination. Endpoint-specific response schemas, lock ordering, mutation transaction boundaries and ownership checks remain unchanged. Separate domain modules are retained rather than creating broad moves without live regression evidence.

### R15 security and dependency consolidation

`app/security/tokens.py` owns JWTs and all opaque token generation/hashing. Purpose-specific public functions remain separate; the prefixes, lengths, hash format and error messages are unchanged. Token lookup, expiry, consumption and transaction rules remain in their respective domain services. Registration, password reset and staff invitation request validators delegate to `PasswordManager.validate_new_password` after Pydantic field validation. The request-scoped `get_unit_of_work` dependency now resides in `app/dependencies/services.py`; `get_db` still owns rollback on request failure and session cleanup. Explicit Unit of Work commits and repository boundaries remain unchanged.

### R16 repository and service consolidation

`app/repositories/catalog.py` now contains the category, product, image and variant repositories; `app/repositories/delivery.py` contains address, coverage and zone repositories. Model-specific types and methods remain distinct. Checkout receipt persistence and checkout-specific locking statements now live on `OrderRepository` in `app/repositories/orders.py`; `SqlAlchemyUnitOfWork.orders` is the sole order/checkout persistence entry. The lock order and explicit commits in `CODCheckoutService` are unchanged. `CustomerOrderService` is now colocated with `OrderManagementService` in `app/services/order_management.py` but retains its separate read-only interface. Internal imports use owning modules rather than eager service-package reexports. Old internal module paths and the former `uow.checkout` attribute are retired.

### R21 domain consolidation

Catalog category/product metadata lives in `app/services/catalog_admin.py`; variant and media operations live in `app/services/catalog_admin_media.py`. Their distinct permissions and media compensation remain intact. The request and response models share `app/schemas/catalog_admin.py`. Stock receiving, adjustment and batch status share `InventoryWriteService` in `app/services/inventory_writes.py`. The two FastAPI providers remain distinct to preserve dependency overrides and endpoint wiring; no extra transaction layer was introduced.

### R25 model and schema consolidation

`app/models/commerce.py` owns the durable `CheckoutRequest` mapping, and `app/models/identity.py` owns `AuthRateLimitBucket`. Both retain their package-level exports, table definitions and indexes. `app/schemas/delivery.py` owns customer address and delivery contracts; named staff and address pagination schemas inherit the same `PaginationMeta` field declarations. `get_customer_assistant_service` reuses the existing catalog-service factory without changing the dependency graph. The separate inventory providers remain intentional override boundaries.
