# Local deployment and rollback — not production-approved

The default `compose.yaml` now describes a **candidate** Next.js cutover. It does not prove a working deployment. The original static frontend and PHP code are preserved byte-for-byte inside `legacy/source.zip`; `compose.rollback.yaml` selects the unchanged static frontend without changing PostgreSQL or FastAPI. The gateway is bound to `127.0.0.1:8080` by default. Do not expose this stack publicly until the [current release gates](../../docs/DEPLOYMENT.md) are met.

## Prerequisites and install (do not bypass the lockfile gate)

Install Node 22.13+, Python 3.11–3.13 and Docker Engine with current Compose v2 (`up --wait` support). Follow the [development setup](../../docs/DEVELOPMENT.md) to generate and review the missing npm lockfile. From the repository root run:

```bash
python scripts/acceptance/acceptance.py --stage source
python scripts/acceptance/acceptance.py --stage backend
python scripts/acceptance/acceptance.py --stage build
```

The Next.js Docker build requires the reviewed lockfile; never fabricate it or substitute an unlocked install. Source tests require the complete host/CI checkout, not just the frontend build context.

For a fresh local demo use `python scripts/local_setup.py` (from repository root), or copy `deploy/local/.env.example` to `deploy/local/.env`. Review **all** secrets privately, and ensure the encoded database password agrees with `POSTGRES_PASSWORD`. Never commit `.env`. The default `APP_ENV=development`, disabled AI provider and disabled email delivery are for local demos, not a public deployment. If email or external AI are enabled for release, verify those independently. No seed records are inserted.

## Disposable PostgreSQL database initialization

For a **new empty** local/demo database, and only after reviewing the warning printed by the script:

```bash
bash deploy/local/bootstrap-empty-db.sh
```

It waits for PostgreSQL TCP health, refuses nonempty public schemas, validates the Phase 4 baseline and upgrades with Alembic to `0012_customer_ai_conversations`. It does not seed accounts or stock. For a populated database, never use this script; take a verified backup and follow a reviewed Alembic upgrade plan.

## Candidate start and read-only smoke test

```bash
docker compose --env-file deploy/local/.env -f deploy/local/compose.yaml config -q
docker compose --env-file deploy/local/.env -f deploy/local/compose.yaml up -d --build
python scripts/release/smoke_next.py --base-url http://127.0.0.1:8080
python scripts/release/source_audit.py
```

- Storefront: `http://127.0.0.1:8080/`
- Manager: `http://127.0.0.1:8080/manager/login`
- API: `http://127.0.0.1:8080/api/v1/`
- API liveness/readiness: `/api/v1/health/live` and `/api/v1/health/ready`

For browser authentication, `CORS_ORIGINS` must contain the **exact** host and port you open. The example includes both `127.0.0.1:8080` and `localhost:8080`; a custom host must be added explicitly. Next.js API rewrites use `api:8000` at **build and runtime** in Docker, because Next resolves rewrite targets during its production build.

The gateway (`gateway`, Nginx) serves `/api/` and `/media/` directly from `api:8000`, and forwards other routes to `frontend:3000` (Next.js standalone). The gateway sets no cookie domain or path override, and keeps FastAPI's HttpOnly refresh cookies on the browser's same origin. The Next.js server itself also has a server-only `API_INTERNAL_ORIGIN=http://api:8000` rewrite for local direct access. Media uploads remain in the named `media` volume; PostgreSQL remains in `pgdata`.

The old `index.html#/...` and `manager.html#/...` bookmarks are mapped by a **strict allowlisted** browser bridge. `verify-email/index.html?token=...` is redirected by the gateway. Unsupported old hashes fall back to the relevant home. Unknown URLs are not redirected externally. An old page hash is not visible to the server, which is why the bridge is client-side.

## Live acceptance (must be run before any GO)

Use a **separate disposable test database** and intentionally create test accounts, catalog, stock and zones through the existing application/bootstrap process. Do not use permanent data or automated seed records. Execute the N05–N13 checklists under `web/e2e/` along with the N14 cross-role checklist. Record the tested deployment commit, browser versions, PostgreSQL revision, timestamps and actual evidence (redact PII and tokens).

Validate customer register/login/refresh/logout, catalog, cart, delivery quote and same-key COD retry; manager category/product/variant/media/stock receiving; order fulfillment, explicit COD collection and customer tracking; permission isolation and stock reservation concurrency. Restart `frontend`, `gateway` and `api` and verify media persists, but **do not delete named volumes**. Test that historical order totals and fees remain unchanged after catalog/zone updates. Check real browser responsive screenshots and accessibility. Verify HTTPS, secure cookies, SMTP, AI, backups and operational alerts separately if enabled.

`smoke_next.py` is read-only and cannot certify checkout or financial integrity. A HTTP 200 route is not proof of functional browser behavior. `scripts/release/preflight.py` reports only **prerequisites**, not a release approval.

## Roll back to the original static frontend

When a candidate deployment is unhealthy, stop new order writes before deciding whether to roll back application traffic. Avoid changing schema or application data as part of UI rollback. From the same project root and configured `.env`:

```bash
docker compose --env-file deploy/local/.env -f deploy/local/compose.yaml -f deploy/local/compose.rollback.yaml up -d --build frontend gateway
python scripts/legacy_smoke/smoke_http.py --base-url http://127.0.0.1:8080
```

The overlay verifies the archive and extracts only its static frontend into the original static Nginx image and makes the gateway forward to `frontend:8080`. `api`, `db`, and named volumes remain in place. Keep the overlay in use for subsequent Compose invocations while on the legacy UI; invoking the base Compose file alone selects the Next.js candidate again. To retry Next.js after fixing issues, use the base Compose file with no rollback overlay. **Never run `docker compose down -v` during rollback**, and never drop or downgrade the database just to roll back frontend assets.

## Release decision

**N14 = NO-GO in the producing environment.** There was no resolved npm lockfile, usable Docker runtime, running PostgreSQL, or browser-connected API. In particular, the Next.js build and real COD/order-stock/permission flows were **not** verified. Source tests and gateway configuration checks alone do not authorize public cutover. See [current release gates](../../docs/DEPLOYMENT.md) and the archived N14 reports for historical evidence.

## N15 additional acceptance automation

After N14, the optional N15 hardening step introduces `scripts/acceptance/acceptance.py` and a GitHub Actions source/build gate. Run `--stage source` for dependency-free regressions; run `--stage build` after generating and reviewing the real lockfile online; run `--stage stack` only against an already configured disposable deployment. All stages issue `production_decision=NO_GO` pending live browser/DB, visual, rollback, backup, HTTPS and manual review. Details: `scripts/acceptance/README.md`. N15 also fixes location-specific Nginx security header inheritance and strict verification-redirect inspection.
