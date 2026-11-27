# Project structure and navigation

The active project is named `eShop-Assistant`. `web/` is the active Next.js frontend; the separate historical source archive contains its own `frontend/` and must not be extracted into the active project. `backend/` is the FastAPI application. The organizational pass changes paths, not API routes, database migrations, service names, dependency versions or business behavior.

## Backend

```text
backend/
├── app/
│   ├── main.py         FastAPI entry point
│   ├── api/v1/         Routes and HTTP helpers
│   ├── core/           Settings and runtime configuration
│   ├── db/             Database sessions and infrastructure
│   ├── dependencies/   Request dependencies and service wiring
│   ├── middleware/     Request processing
│   ├── models/         SQLAlchemy models
│   ├── repositories/   Database access
│   ├── schemas/        API request and response contracts
│   ├── security/       Security primitives
│   ├── services/       Business rules by domain
│   └── workers/        Background maintenance and processing
├── alembic/            Versioned database migrations
├── scripts/            Backend operational CLIs
├── tests/              Named functional and regression tests
│   └── integration/    Opt-in PostgreSQL integration tests
└── pyproject.toml      Python dependencies and tooling
```

## Frontend

```text
web/
├── src/
│   ├── app/            Next.js route files and layouts
│   ├── components/     Catalog, customer, manager and shared UI
│   ├── lib/            Domain clients, sessions and shared utilities
│   └── styles/         Shared and domain stylesheets
├── config/             Server API origin configuration
├── compatibility/      Legacy bookmark bridge and frozen route evidence
├── e2e/                Manual browser acceptance scenarios
├── tests/              Dependency-free TypeScript/JavaScript tests
├── package.json         npm scripts and dependencies
├── next.config.ts      Next.js configuration
├── tsconfig.json       Full application typecheck configuration
└── tsconfig.contracts.json  Scoped strict contract checks
```

## Find a feature

| Feature | Backend | Frontend |
|---|---|---|
| Authentication | `app/services/authentication.py`, `registration.py`, `sessions.py` | `src/lib/auth/`, `src/components/customer/` |
| Catalog | `app/services/catalog.py`, `catalog_admin.py` | `src/lib/catalog/`, `src/components/catalog/`, `src/lib/manager/catalog-admin-client.ts` |
| Inventory | `app/services/inventory_writes.py`, `inventory_reporting.py` | `src/lib/manager/inventory-client.ts`, `src/components/manager/inventory-panel.tsx` |
| Cart and checkout | `app/services/customer_cart.py`, `order_management.py` | `src/lib/cart/`, `src/lib/checkout/` |
| Orders and delivery | `app/services/order_management.py`, `delivery_serviceability.py` | `src/lib/orders/`, `src/lib/manager/order-delivery-client.ts` |
| AI assistant | `app/services/customer_assistant.py` | `src/lib/assistant/`, `src/components/customer/assistant-panel.tsx` |

Backend paths are relative to `backend/`; frontend paths are relative to `web/`.

## Operational directories

| Directory | Purpose |
|---|---|
| `scripts/acceptance/` | Unified acceptance runner and gateway checks |
| `scripts/release/` | Release preflight, source audit and read-only gateway smoke |
| `scripts/legacy_smoke/` | Original static-site verification only |
| `scripts/backend/` | Windows backend maintenance wrappers |
| `scripts/database/` | Database setup and static validation |
| `deploy/local/` | Local Compose stack and rollback overlay |
| `docs/history/` | Original JSON evidence; paths within records reflect the date they were generated |
| `legacy/` | Immutable rollback bundle and checksum |

## Naming conventions

Python modules and scripts use snake_case; frontend modules and components use kebab-case. Tests describe their domain and behavior rather than implementation phases. Next.js special route names (`page.tsx`, `layout.tsx`, route groups and dynamic segments), Alembic revision filenames, PostgreSQL SQL migration filenames and archive member names remain unchanged. Do not rename these casually: their names may be framework contracts, migration references or checksum witnesses.

## Path changes

| Previous | Current |
|---|---|
| `Product-Ordering-System-main/` | `eShop-Assistant/` |
| `frontend-next/` | `web/` |
| `frontend-next/migration/` | `web/compatibility/` |
| `deploy/mvp/` | `deploy/local/` |
| `scripts/n14/` | `scripts/release/` |
| `scripts/n15/` | `scripts/acceptance/` |
| `scripts/mvp11/` | `scripts/legacy_smoke/` |
| `docs/*-validation.json` | `docs/history/*-validation.json` |
| `docs/history-manifest.json` | `docs/history/history-manifest.json` |
| `docs/r05-css-pruning.json` | `docs/history/r05-css-pruning.json` |
| `frontend-next/tsconfig.s05.json` | `web/tsconfig.contracts.json` |
| `npm run typecheck:s05` | `npm run typecheck:contracts` |

The individual renamed test and source files are listed below. All files not listed follow their parent directory moves only.

| Previous file | Current file |
|---|---|
| `.github/workflows/nextjs-release-validation.yml` | `.github/workflows/application-validation.yml` |
| `backend/tests/integration/test_mvp01_postgresql_cart.py` | `backend/tests/integration/test_postgresql_cart.py` |
| `backend/tests/integration/test_mvp03_postgresql_cod_checkout.py` | `backend/tests/integration/test_postgresql_cod_checkout.py` |
| `backend/tests/integration/test_mvp04_postgresql_order_lifecycle.py` | `backend/tests/integration/test_postgresql_order_lifecycle.py` |
| `backend/tests/integration/test_mvp05_postgresql_delivery.py` | `backend/tests/integration/test_postgresql_delivery.py` |
| `backend/tests/integration/test_mvp06_postgresql_customer_assistant.py` | `backend/tests/integration/test_postgresql_customer_assistant.py` |
| `backend/tests/integration/test_mvp07_postgresql_ai_conversations.py` | `backend/tests/integration/test_postgresql_ai_conversations.py` |
| `backend/tests/integration/test_phase7_postgresql_acceptance.py` | `backend/tests/integration/test_postgresql_customer_account_acceptance.py` |
| `backend/tests/integration/test_phase9_postgresql_adjustments.py` | `backend/tests/integration/test_postgresql_adjustments.py` |
| `backend/tests/integration/test_phase9_postgresql_milestone_acceptance.py` | `backend/tests/integration/test_postgresql_inventory_acceptance.py` |
| `backend/tests/integration/test_phase9_postgresql_receiving.py` | `backend/tests/integration/test_postgresql_receiving.py` |
| `backend/tests/integration/test_phase9_postgresql_reservations.py` | `backend/tests/integration/test_postgresql_reservations.py` |
| `backend/tests/test_mvp01_customer_cart.py` | `backend/tests/test_customer_cart.py` |
| `backend/tests/test_mvp02_cart_quote.py` | `backend/tests/test_cart_quote.py` |
| `backend/tests/test_mvp03_cod_checkout.py` | `backend/tests/test_cod_checkout.py` |
| `backend/tests/test_mvp04_order_management.py` | `backend/tests/test_order_management.py` |
| `backend/tests/test_mvp05_delivery_tracking.py` | `backend/tests/test_delivery_tracking.py` |
| `backend/tests/test_mvp06_customer_assistant.py` | `backend/tests/test_customer_assistant.py` |
| `backend/tests/test_mvp07_ai_conversations.py` | `backend/tests/test_ai_conversations.py` |
| `backend/tests/test_phase10_part1_cart_coupon_contracts.py` | `backend/tests/test_cart_coupon_contracts.py` |
| `backend/tests/test_phase7_customer_account_acceptance.py` | `backend/tests/test_customer_account_acceptance.py` |
| `backend/tests/test_phase8_part1_catalog_contracts.py` | `backend/tests/test_catalog_contracts.py` |
| `backend/tests/test_phase8_part2_category_api.py` | `backend/tests/test_category_api.py` |
| `backend/tests/test_phase8_part2_category_service.py` | `backend/tests/test_category_service.py` |
| `backend/tests/test_phase8_part3_product_api.py` | `backend/tests/test_product_api.py` |
| `backend/tests/test_phase8_part3_product_service.py` | `backend/tests/test_product_service.py` |
| `backend/tests/test_phase8_part4_variant_api.py` | `backend/tests/test_variant_api.py` |
| `backend/tests/test_phase8_part4_variant_service.py` | `backend/tests/test_variant_service.py` |
| `backend/tests/test_phase8_part5_catalog_visibility.py` | `backend/tests/test_catalog_visibility.py` |
| `backend/tests/test_phase8_part5_image_api.py` | `backend/tests/test_image_api.py` |
| `backend/tests/test_phase8_part5_image_service.py` | `backend/tests/test_image_service.py` |
| `backend/tests/test_phase8_part5_media_storage.py` | `backend/tests/test_media_storage.py` |
| `backend/tests/test_phase8_part5_unset_primary_recovery.py` | `backend/tests/test_unset_primary_recovery.py` |
| `backend/tests/test_phase8_part6_catalog_acceptance.py` | `backend/tests/test_catalog_acceptance.py` |
| `backend/tests/test_phase9_part1_inventory_contracts.py` | `backend/tests/test_inventory_contracts.py` |
| `backend/tests/test_phase9_part2_receiving_api.py` | `backend/tests/test_receiving_api.py` |
| `backend/tests/test_phase9_part2_receiving_service.py` | `backend/tests/test_receiving_service.py` |
| `backend/tests/test_phase9_part3_adjustment_api.py` | `backend/tests/test_adjustment_api.py` |
| `backend/tests/test_phase9_part3_adjustment_service.py` | `backend/tests/test_adjustment_service.py` |
| `backend/tests/test_phase9_part4_repository.py` | `backend/tests/test_inventory_repository.py` |
| `backend/tests/test_phase9_part4_reservations.py` | `backend/tests/test_inventory_reservations.py` |
| `backend/tests/test_phase9_part5_inventory_reporting.py` | `backend/tests/test_inventory_reporting.py` |
| `backend/tests/test_phase9_part6_inventory_acceptance.py` | `backend/tests/test_inventory_acceptance.py` |
| `backend/tests/test_r04_backend_refactoring.py` | `backend/tests/test_catalog_order_regressions.py` |
| `backend/tests/test_s06_shared_backend.py` | `backend/tests/test_shared_backend_helpers.py` |
| `frontend-next/e2e/N05_CART_BROWSER_SCENARIOS.md` | `web/e2e/cart-browser-scenarios.md` |
| `frontend-next/e2e/N06_ADDRESS_CHECKOUT_BROWSER_SCENARIOS.md` | `web/e2e/address-checkout-browser-scenarios.md` |
| `frontend-next/e2e/N07_CUSTOMER_ORDER_BROWSER_SCENARIOS.md` | `web/e2e/customer-order-browser-scenarios.md` |
| `frontend-next/e2e/N08_ASSISTANT_BROWSER_SCENARIOS.md` | `web/e2e/assistant-browser-scenarios.md` |
| `frontend-next/e2e/N09_MANAGER_BROWSER_SCENARIOS.md` | `web/e2e/manager-browser-scenarios.md` |
| `frontend-next/e2e/N10_CATALOG_ADMIN_BROWSER_SCENARIOS.md` | `web/e2e/catalog-admin-browser-scenarios.md` |
| `frontend-next/e2e/N11_VARIANTS_IMAGES_BROWSER_SCENARIOS.md` | `web/e2e/variants-images-browser-scenarios.md` |
| `frontend-next/e2e/N12_INVENTORY_BROWSER_SCENARIOS.md` | `web/e2e/inventory-browser-scenarios.md` |
| `frontend-next/e2e/N13_MANAGER_ORDERS_DELIVERY_BROWSER_SCENARIOS.md` | `web/e2e/manager-orders-delivery-browser-scenarios.md` |
| `frontend-next/e2e/N14_FULL_BROWSER_ACCEPTANCE.md` | `web/e2e/full-browser-acceptance.md` |
| `frontend-next/src/lib/assistant/assistant-core.ts` | `web/src/lib/assistant/assistant-client.ts` |
| `frontend-next/src/lib/auth/session-core.ts` | `web/src/lib/auth/customer-session.ts` |
| `frontend-next/src/lib/cart/cart-core.ts` | `web/src/lib/cart/cart-client.ts` |
| `frontend-next/src/lib/catalog/catalog-core.ts` | `web/src/lib/catalog/catalog-client.ts` |
| `frontend-next/src/lib/checkout/checkout-core.ts` | `web/src/lib/checkout/checkout-client.ts` |
| `frontend-next/src/lib/manager/catalog-admin-core.ts` | `web/src/lib/manager/catalog-admin-client.ts` |
| `frontend-next/src/lib/manager/inventory-core.ts` | `web/src/lib/manager/inventory-client.ts` |
| `frontend-next/src/lib/manager/manager-core.ts` | `web/src/lib/manager/workspace-access.ts` |
| `frontend-next/src/lib/manager/order-delivery-core.ts` | `web/src/lib/manager/order-delivery-client.ts` |
| `frontend-next/src/lib/manager/order-ui-core.ts` | `web/src/lib/manager/payment-presentation.ts` |
| `frontend-next/src/lib/orders/orders-core.ts` | `web/src/lib/orders/orders-client.ts` |
| `frontend-next/tsconfig.s05.json` | `web/tsconfig.contracts.json` |
| `scripts/database/setup-postgresql-phase4.ps1` | `scripts/database/setup-postgresql-baseline.ps1` |
