# Development

Python 3.11–3.13, Node 22.13+ required (22 LTS recommended), PostgreSQL. Copy `backend/.env.example` to `backend/.env` and configure private DB URL, JWT secret and exact browser origin. Never commit secrets. From root:

```sh
cd backend
python -m venv .venv
# Activate: source .venv/bin/activate (Unix) or .venv\Scripts\Activate.ps1 (PowerShell)
python -m pip install -e ".[dev]"
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Follow [database](DATABASE.md) before live transactions. Liveness `/api/v1/health/live` is distinct from DB readiness `/api/v1/health/ready`. Use explicit `scripts/backend/bootstrap-super-admin.ps1` with private bootstrap values; no seed records. Configure JWT, distinct rate-limit HMAC, SMTP, encrypted email outbox, media and optional provider using `.env.example`. Console email is local only. `scripts/backend/test-smtp.ps1` and `run-email-worker.ps1` require reviewed settings. Outbox delivery is at-least-once. `python -m app.workers.media_cleanup` is dry-run by default; review backups before applying deletion. `python -m app.workers.inventory_reservation_expiry_cli --limit 100` is the order-aware mutating expiry worker; run only against intended DB.

## Frontend

S05 uses Node native TypeScript stripping for dependency-free tests. Node 20 is no longer supported by the frontend test script. Use `npm run typecheck:contracts` to strictly check all 25 migrated modules (TypeScript compiler required); this is not a full application typecheck.

The reviewed npm lockfile is missing. On an online machine resolve existing pinned versions and review/commit the real lockfile (do not fabricate or silently change dependencies):

```sh
cd web
npm install --package-lock-only --ignore-scripts --no-audit --no-fund
# Review and commit package-lock.json first
npm ci --ignore-scripts --no-audit --no-fund
npm run dev
```

Open `http://localhost:3000`. `API_INTERNAL_ORIGIN` defaults to `http://127.0.0.1:8000`, set via `.env.local` if needed. Never point it at Next.js itself. Docker uses `http://api:8000` internally. Set backend CORS to exact origin, not `*`; no browser-visible secrets. Use separate profiles for staff/customer testing. See [testing](TESTING.md) and [deployment](DEPLOYMENT.md).

## Shared validation commands

From the project root, use `python scripts/acceptance/acceptance.py --stage source`, `--stage backend`, and `--stage build` (same runner used in CI). Windows `scripts/backend/test.ps1` delegates to the backend stage and `test-integration.ps1` delegates to the explicitly guarded integration stage. Use the Compose runbook for startup/rollback; no new startup mechanism or environment variables are required.

## S09 runtime preflight

From the project root, run `python scripts/acceptance/acceptance.py --stage dependencies` to check registry connectivity and lockfile status. This does not install packages. On a connected machine, verify exact dependency pins in `web/package.json` against the registry before generating the lockfile. If npm reports ETARGET, review the specific unavailable version rather than using `--force` or silently changing versions. Run `python scripts/acceptance/acceptance.py --stage build` after reviewing the lockfile. The new `--stage runtime` starts a real loopback FastAPI server on an ephemeral port and checks root, liveness/request ID, a structured 404 and OpenAPI when enabled; no DB connection or business writes are attempted. Run the integration and stack stages separately using the disposable environment in the deployment runbook.

## S10: recommended local execution (Docker Compose)

Use this path for a new disposable local installation. It avoids running separate host PostgreSQL and API services. Install Python 3.11–3.13, Node 22.13+ (22 LTS recommended), and current Docker Compose v2 with `up --wait` support. On Windows, use Git Bash or WSL for the shell bootstrap and make sure Docker is accessible there; the commands below use a POSIX shell. Start Docker Desktop/Engine first.

1. From the repository root, verify npm connectivity and resolve the exact existing package pins. Stop on DNS, ETARGET or dependency errors; do not use `--force` or replace pins without review.

   ```sh
   node --version
   npm --version
   docker compose version
   npm ping
   cd web
   npm install --package-lock-only --ignore-scripts --no-audit --no-fund
   cd ..
   ```

   Review `web/package-lock.json` and commit it before proceeding. If a package version is unavailable, capture the exact npm error for correction. The lockfile is not included in S10.

2. Prepare a private local environment (does not start Docker, initialize any database or seed data):

   ```sh
   python scripts/local_setup.py
   docker compose --env-file deploy/local/.env -f deploy/local/compose.yaml config -q
   ```

   The helper generates independent random database and JWT secrets, uses the same database password in both settings, and never replaces an existing `.env`. Review existing configuration and ensure no exported shell variables override it. Keep `.env` private; on Windows also restrict access via filesystem permissions.

3. Only for a new empty disposable database, initialize the schema. Do not run against a populated database or an existing volume with unknown contents. The script now waits for PostgreSQL health over TCP and refuses any nonempty public schema.

   ```sh
   bash deploy/local/bootstrap-empty-db.sh
   docker compose --env-file deploy/local/.env -f deploy/local/compose.yaml up -d --build --wait --wait-timeout 180
   python scripts/acceptance/acceptance.py --stage stack --base-url http://127.0.0.1:8080
   ```

   Open `http://127.0.0.1:8080/` (customer) and `http://127.0.0.1:8080/manager/login` (staff). Confirm `/api/v1/health/ready` reports readiness. No users or products are automatically created. For explicit first-admin creation, use the existing bootstrap CLI from the project root with private input (Bash):

   ```sh
   read -r -p "Admin name: " BOOTSTRAP_SUPER_ADMIN_NAME
   read -r -p "Admin username: " BOOTSTRAP_SUPER_ADMIN_USERNAME
   read -r -p "Admin email: " BOOTSTRAP_SUPER_ADMIN_EMAIL
   read -r -s -p "Admin password: " BOOTSTRAP_SUPER_ADMIN_PASSWORD; echo
   export BOOTSTRAP_SUPER_ADMIN_NAME BOOTSTRAP_SUPER_ADMIN_USERNAME BOOTSTRAP_SUPER_ADMIN_EMAIL BOOTSTRAP_SUPER_ADMIN_PASSWORD
   docker compose --env-file deploy/local/.env -f deploy/local/compose.yaml run --rm -e BOOTSTRAP_SUPER_ADMIN_NAME -e BOOTSTRAP_SUPER_ADMIN_USERNAME -e BOOTSTRAP_SUPER_ADMIN_EMAIL -e BOOTSTRAP_SUPER_ADMIN_PASSWORD api python scripts/bootstrap_super_admin.py
   unset BOOTSTRAP_SUPER_ADMIN_NAME BOOTSTRAP_SUPER_ADMIN_USERNAME BOOTSTRAP_SUPER_ADMIN_EMAIL BOOTSTRAP_SUPER_ADMIN_PASSWORD
   ```

   This is an intentional account creation, not automatic seeding. The CLI checks the Alembic head and refuses a duplicate first-admin bootstrap. Do not share its output containing account details.

4. For subsequent starts, use the same Compose `up -d` command without re-running bootstrap. To stop without deleting data, use `docker compose --env-file deploy/local/.env -f deploy/local/compose.yaml stop`. Never use `down -v` on retained data.

5. Run full backend/build gates in a prepared host environment as described above. The separate guarded PostgreSQL integration suite and browser/rollback checks are still required. For failures, provide the first error message (redact tokens, passwords and DB URLs), and `docker compose ... ps` output if applicable. A successful startup is not production acceptance.

## F01: local runtime checkpoint

The R30 API starts on loopback, but F01 remains incomplete until the full stack runs. The Compose API health check now requires database readiness rather than liveness alone. Readiness only checks a database query; the existing empty-database bootstrap and schema verification remain mandatory.

Use the S10 commands above on a Docker-enabled, connected machine. Do not proceed to authenticated workflows until the stack smoke passes. If npm reports `EAI_AGAIN`, resolve registry DNS/connectivity first. If a version is unavailable, report the exact `ETARGET`; no dependency pins have been changed. No lockfile was generated in the offline environment.
