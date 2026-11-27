# Database and migrations

PostgreSQL 15+; never apply these SQL scripts to legacy MySQL. For a **new empty disposable** Compose database, configure the private environment and follow [deployment](DEPLOYMENT.md), then run `bash deploy/local/bootstrap-empty-db.sh`. It refuses a nonempty public schema, applies `001_initial_schema.sql`, `002_phase4_schema_hardening.sql`, `003_phase4_validation.sql`, verifies the baseline, stamps `0001_phase4_baseline`, upgrades to head and verifies the live result. No seeds.

For local Windows development use `scripts/database/setup-postgresql-baseline.ps1`, `scripts/backend/verify-live-schema.ps1 -Phase4Baseline`, `scripts/backend/stamp-baseline.ps1`, `scripts/backend/upgrade-db.ps1`, in that order for a fresh baseline. For an existing populated database, inspect current revision, back up and review an upgrade plan. Never bootstrap an existing DB, manually stamp unverified schemas, edit applied migrations, use `Base.metadata.create_all()` or apply both reference SQL and Alembic changes twice.

## Current revisions

- `0001_phase4_schema_baseline.py`
- `0002_refresh_token_history.py`
- `0003_email_verification_tokens.py`
- `0004_staff_invitations.py`
- `0005_auth_rate_limit_buckets.py`
- `0006_auth_session_audit_indexes.py`
- `0007_encrypted_email_outbox.py`
- `0008_customer_email_change_requests.py`
- `0009_delivery_zone_coverages.py`
- `0010_inventory_operation_requests.py`
- `0011_mvp_cod_checkout_requests.py`
- `0012_customer_ai_conversations.py`

Expected head: `0012_customer_ai_conversations`. Inventory availability is a view, not an ORM-managed table. `database/postgresql/` holds corresponding SQL references. From `backend/`, `python scripts/validate_orm_schema.py` performs static ORM/DDL comparison; `python scripts/verify_live_schema.py` checks the configured live schema; `alembic current` and `alembic heads` inspect revisions. Live locking and backup/restore require separate acceptance.

## Historical logical ERD

The following baseline diagram is retained for orientation only, not an exhaustive current physical schema. Later migrations above extend it.

```mermaid
erDiagram
    USERS ||--o{ CUSTOMER_ADDRESSES : owns
    USERS ||--o{ USER_SESSIONS : has
    USERS ||--o{ CARTS : owns
    CARTS ||--o{ CART_ITEMS : contains
    CATEGORIES ||--o{ PRODUCTS : groups
    CATEGORIES o|--o{ CATEGORIES : parent_of
    PRODUCTS ||--o{ PRODUCT_VARIANTS : has
    PRODUCTS ||--o{ PRODUCT_IMAGES : displays
    PRODUCT_VARIANTS ||--o{ CART_ITEMS : selected_as
    PRODUCT_VARIANTS ||--o{ INVENTORY_BATCHES : stocked_in
    PRODUCT_VARIANTS ||--o{ INVENTORY_RESERVATIONS : reserved_as
    INVENTORY_BATCHES ||--o{ INVENTORY_MOVEMENTS : records
    INVENTORY_BATCHES ||--o{ INVENTORY_RESERVATIONS : held_by
    INVENTORY_BATCHES ||--o{ ORDER_ITEM_BATCHES : allocated_from

    USERS ||--o{ ORDERS : places
    CUSTOMER_ADDRESSES o|--o{ ORDERS : selected_for
    DELIVERY_ZONES o|--o{ ORDERS : serves
    DELIVERY_SLOTS o|--o{ ORDERS : schedules
    COUPONS o|--o{ ORDERS : applied_to
    ORDERS ||--|{ ORDER_ITEMS : contains
    PRODUCTS o|--o{ ORDER_ITEMS : historical_product
    PRODUCT_VARIANTS o|--o{ ORDER_ITEMS : historical_variant
    ORDER_ITEMS ||--o{ ORDER_ITEM_BATCHES : allocated_from
    ORDER_ITEMS ||--o{ INVENTORY_RESERVATIONS : reserves
    ORDERS ||--o{ ORDER_STATUS_HISTORY : records
    ORDERS ||--o{ PAYMENT_TRANSACTIONS : paid_by
    ORDERS ||--o{ INVENTORY_MOVEMENTS : affects
    ORDERS ||--o{ COUPON_REDEMPTIONS : redeems

    DELIVERY_ZONES ||--o{ DELIVERY_ZONE_SLOTS : enables
    DELIVERY_SLOTS ||--o{ DELIVERY_ZONE_SLOTS : available_in

    USERS ||--o{ SUPPORT_TICKETS : submits
    ORDERS o|--o{ SUPPORT_TICKETS : relates_to
    USERS o|--o{ SUPPORT_TICKETS : assigned_to
    SUPPORT_TICKETS ||--o{ TICKET_MESSAGES : contains
    TICKET_MESSAGES ||--o{ TICKET_ATTACHMENTS : includes
    SUPPORT_TICKETS ||--o{ TICKET_EVENTS : records

    USERS o|--o{ AI_RUNS : requests
    ORDERS o|--o{ AI_RUNS : context_for
    SUPPORT_TICKETS o|--o{ AI_RUNS : context_for
    AI_RUNS ||--o{ AI_RUN_STEPS : contains
    AI_RUNS ||--o{ AI_SUGGESTIONS : produces
    AI_SUGGESTIONS ||--o| AI_APPROVALS : requires

    USERS o|--o{ AUDIT_LOGS : performs
    USERS o|--o{ INVENTORY_MOVEMENTS : performs
    USERS o|--o{ ORDER_STATUS_HISTORY : changes
    USERS o|--o{ KNOWLEDGE_ARTICLES : updates
    USERS o|--o{ STORE_SETTINGS : updates
```

## Main relationship notes

- A `product` can have multiple sellable `product_variants`.
- Cart lines and order lines reference the selected variant.
- Inventory is tracked by variant and batch, not by parent product alone.
- An order can contain multiple order items; each order item can be allocated across one or more inventory batches.
- An order can have multiple payment attempts/transactions.
- A support ticket can optionally reference an order.
- Internal and public ticket messages share a table but use a visibility field; API authorization must enforce visibility.
- Customer and manager AI requests are recorded in `ai_runs`; individual operational tool steps are recorded in `ai_run_steps`.
- AI suggestions can have an approval record before a consequential action is applied.
- `variant_inventory_availability` is a view over `product_variants` and `inventory_batches`, not a separate stock table.
