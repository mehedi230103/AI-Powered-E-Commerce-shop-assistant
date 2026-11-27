# Application acceptance checks

The published Next.js migration roadmap has **14 parts**. N15 is an extra release-hardening step and is **not** a substitute for the N14 browser, PostgreSQL or rollback acceptance plan. No migration feature or database schema is changed here.

## Run on the full project checkout

```bash
python scripts/acceptance/acceptance.py --stage source --json-output n15-source-evidence.json
```

Source mode runs the existing Next.js and original-frontend regression suites, PHP tests, two focused FastAPI suites, the original-source/route audit, the N15 unit tests and syntax checks of both Nginx gateway configs. Nginx syntax is checked using temporary loopback upstream replacements; it does not demonstrate real container DNS or gateway operation.

## Complete the missing lockfile and real Next.js build

On a machine with npm registry connectivity:

```bash
cd web
npm install --package-lock-only --ignore-scripts --no-audit --no-fund
# Inspect and commit package-lock.json; never fabricate it or change pinned versions silently.
cd ..
python scripts/acceptance/acceptance.py --stage build --json-output n15-build-evidence.json
```

Build mode checks JSON object shapes, the npm lock's root manifest and resolved direct dependency entries (including exact version pins), then runs `npm ci --ignore-scripts --no-audit --no-fund`, `npm run lint`, `npm run typecheck` and `npm run build`. After installation, lint and semantic typecheck run independently to expose both failures; the production build requires both to pass. It does **not** generate a lockfile, use seed data or claim that successful static tests replace semantic typechecking.

The `.github/workflows/application-validation.yml` workflow repeats the source, complete non-integration backend, static ORM/DDL and locked-build checks on GitHub Actions. It intentionally **fails** until a real, reviewed lockfile is committed. CI cannot approve the production release without live-stack checks.

## Backend regression and opt-in integration (S07)

```bash
python scripts/acceptance/acceptance.py --stage backend
python scripts/acceptance/acceptance.py --stage integration
```

Backend mode runs all unit/API tests and static ORM/DDL validation, excluding every test under `backend/tests/integration/` and clearing inherited database target variables. Integration mode refuses to run unless `CONFIRM_DISPOSABLE_TEST_DATABASE=YES` and `TEST_DATABASE_URL` is a PostgreSQL URL with a test-named database and no query options. The database must already be migrated, verified disposable, and contain no production data. The runner sets `DATABASE_URL` to that same target for the integration subprocess. A name check is not proof of isolation; verify the server and credentials yourself. Integration does not create or migrate a database. For reviewed migration acceptance on Windows use the existing `scripts/backend/acceptance.ps1`. The integration runner checks temporary JUnit execution counts and refuses a pass if any selected test is skipped, no tests execute, or evidence is missing. Only aggregate status is retained; the temporary XML is deleted.

## Validate an already-running disposable stack (read-only)

Create a private `deploy/local/.env` from the example and configure an isolated PostgreSQL database. After following the N14 deployment runbook to start it, use:

```bash
python scripts/acceptance/acceptance.py --stage stack --base-url http://127.0.0.1:8080 --json-output n15-stack-evidence.json
```

This checks `docker compose config -q` and invokes the read-only N14 gateway smoke test. The smoke check now **does not follow redirects**; the verification bridge must return an exact local `302 Location`. It cannot be fooled by a 200 from a different origin. The script never starts Docker, creates customers/orders, collects COD, mutates stock or performs a rollback.

For actual business-flow acceptance, use `web/e2e/full-browser-acceptance.md` and `deploy/local/README.md`, test with deliberately created disposable records, record screenshots and terminal/CI logs, and rehearse the N14 rollback overlay with the **same** named volumes. Never use `docker compose down -v` for rollback.

## Meaning of the JSON reports

- `PASS`: the named automated command returned successfully.
- `FAIL`: a command was attempted but failed.
- `BLOCKED`: required lockfile/tool/environment evidence is missing.
- `production_decision: NO_GO` is **always** emitted. The runner cannot self-certify browser privacy, financial integrity, stock concurrency, volume persistence, HTTPS or manual release approval.
- The runner deliberately stores command names, statuses and exit codes, **not** stdout/stderr, token-bearing responses, `.env` values or customer data.

Release sign-off requires all automated gates plus separate real browser, PostgreSQL, rollback, operational and security evidence reviewed by a responsible operator. Source-only or CI-only results are insufficient.

## S09 dependency and runtime preflight

```bash
python scripts/acceptance/acceptance.py --stage dependencies
python scripts/acceptance/acceptance.py --stage runtime
```

Dependencies checks npm registry connectivity and the reviewed lockfile without installation. Runtime launches a real Uvicorn loopback server on an ephemeral port and checks database-free HTTP endpoints, then shuts it down. Neither stage verifies PostgreSQL or the Next.js runtime.
