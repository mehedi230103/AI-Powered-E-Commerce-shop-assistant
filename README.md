# eShop Assistant (SmartStock)

Grocery commerce platform with a customer storefront, staff dashboard, inventory, orders, delivery and AI assistant. The active stack is **Next.js, FastAPI, PostgreSQL and Alembic**.

## Project structure

```text
eShop-Assistant/
├── backend/          FastAPI application, migrations and Python tests
├── web/              Next.js storefront and manager dashboard
├── database/         PostgreSQL baseline and schema scripts
├── deploy/local/     Docker Compose, Dockerfiles and Nginx configuration
├── scripts/          Setup, verification and maintenance commands
├── docs/             Current technical guides
│   └── history/      Original validation reports and archive manifest
└── legacy/           Verified historical source for rollback only
```

See [project structure](docs/PROJECT_STRUCTURE.md) for the source directories, entry points and previous-to-current path mapping.

## Getting started

Follow [development](docs/DEVELOPMENT.md) for prerequisites, dependency resolution and local configuration. For Docker startup, follow [deployment](deploy/local/README.md). Never bootstrap a populated database. No seed data is included.

From the repository root, with Python dependencies installed:

```sh
python scripts/acceptance/acceptance.py --stage source
python scripts/acceptance/acceptance.py --stage backend
python scripts/acceptance/acceptance.py --stage build
```

For frontend-only source tests, enter `web/` and run `npm test` (Node 22.13+). `npm run typecheck:contracts` checks the configured native TypeScript modules; `npm run typecheck` checks the full application after dependencies are installed.

## Documentation

| Guide | Purpose |
|---|---|
| [Architecture](docs/ARCHITECTURE.md) | Application boundaries and data flow |
| [Requirements](docs/REQUIREMENTS.md) | Features and business rules |
| [API](docs/API.md) | Endpoint inventory |
| [Database](docs/DATABASE.md) | Schema and migration safety |
| [Development](docs/DEVELOPMENT.md) | Setup and configuration |
| [Deployment](docs/DEPLOYMENT.md) | Startup, release and rollback |
| [Design system](docs/DESIGN_SYSTEM.md) | UI standards |
| [Testing](docs/TESTING.md) | Regression and live acceptance |
| [Roadmap](docs/ROADMAP.md) | Remaining release gates |
| [Changelog](docs/CHANGELOG.md) | Historical changes |

## Current status

R30 is the completed source-refactoring baseline. F01 verified actual loopback API startup, but PostgreSQL, the locked Next.js build and live browser workflows remain unverified. The folder organization update does not remove these blockers. **Production remains NO-GO.** Preserve `legacy/source.zip` and its checksum for rollback. Historical reports are retained under `docs/history/` without changing their recorded contents or original paths.
