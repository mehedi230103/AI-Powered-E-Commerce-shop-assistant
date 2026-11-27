# Deployment and release gates

**NO-GO.** Use the maintained [Compose runbook](../deploy/local/README.md) for exact commands, empty DB bootstrap, candidate startup, gateway smoke and rollback. [N15 acceptance](../scripts/acceptance/README.md) describes source/backend/build/integration/stack stages.

Release requires real reviewed npm lockfile, npm ci, lint, semantic TS and production build; live Docker/PostgreSQL migration/locking, COD/stock/permission and media checks; browser workflows, visual and accessibility evidence; rollback rehearsal with same named volumes; backup/restore, TLS, secure cookies, SMTP/provider as applicable and explicit approval. Source tests and read-only smoke checks do not establish acceptance. No production data or seeds for testing.

Keep `legacy/source.zip` and its checksum until approved cutover. The rollback overlay selects the archived intermediate frontend without schema downgrade. Never use `docker compose down -v` for rollback. S02 historical documentation companion is not a deployment dependency.
