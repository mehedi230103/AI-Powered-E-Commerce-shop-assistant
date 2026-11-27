# Testing and acceptance

Use one cross-platform runner from the repository root with backend dependencies installed:

| Stage | Command | Scope |
|---|---|---|
| Source | `python scripts/acceptance/acceptance.py --stage source` | Frontend and legacy regression, focused API checks, route/hash and gateway grammar checks |
| Backend | `python scripts/acceptance/acceptance.py --stage backend` | Full non-integration pytest suite and static ORM/DDL |
| Build | `python scripts/acceptance/acceptance.py --stage build` | Reviewed lockfile, npm ci, lint, semantic typecheck, production build |
| Integration | `python scripts/acceptance/acceptance.py --stage integration` | Explicitly confirmed disposable, already migrated PostgreSQL database |
| Stack | `python scripts/acceptance/acceptance.py --stage stack` | Config check and read-only gateway smoke |

Add `--json-output <private evidence path>` to any command. PHP CLI, Nginx, Node 22.13+ and installed backend dev dependencies are required for source checks. Integration additionally requires `TEST_DATABASE_URL` and `CONFIRM_DISPOSABLE_TEST_DATABASE=YES`; the URL must designate a test-named PostgreSQL database without query options. Verify the actual server and database are disposable. No seed data. All tests under `backend/tests/integration/` are marked integration at collection. Never treat skipped tests as live acceptance. See [N15 runbook](../scripts/acceptance/README.md).

Detailed N05–N14 browser scenarios remain under `web/e2e/`. The UI14 matrix below is preserved in full. No live checks are marked passed by S02.


All 21 page route entry points were inventoried from `web/src/app`. This is a static route/ownership mapping and test plan, not rendered evidence. No viewport, screen-reader, keyboard or screenshot acceptance result is marked passed. Use an authorized disposable environment and non-seeded test records only when separately approved.

| Route | Main component | Live checks still required |
|---|---|---|
| `/` | Home / ProductTile | Header, responsive grid, guest quick add, loading/error |
| `/products` | Products / CatalogToolbar | Query filters, pagination, drawer, no clipped controls |
| `/products/[slug]` | ProductDetailInteractive | Images, fractional/whole quantity, guest intent restoration, unavailable options |
| `/login` | LoginForm | Return path, rejection, password controls, sign-in |
| `/register` | RegisterForm | Safe return link, validation, email confirmation |
| `/verify-email` | VerificationForm | Token removal, resend, next link, cross-tab limitation |
| `/cart` | CartPanel | Cart badge, quantity, failure, remove, responsive summary |
| `/checkout` | CheckoutPanel | Add/edit inline, note retention, quote invalidation, COD, unknown outcome/same-key replay |
| `/addresses` | AddressesPanel | Create/edit/default/delete, deep link ownership, dirty draft after slow list load |
| `/orders` | OrdersPanel | Paging, refresh, empty state, account navigation |
| `/orders/[id]` | OrderDetailPanel | Tracking, ownership, cancellation reconciliation |
| `/assistant` | AssistantPanel | History, sending, response, ownership, no write actions |
| `/manager/login` | ManagerLoginForm | Role separation, focus, error and session restore |
| `/manager` | ManagerDashboard | Permission-aware records, unavailable vs zero |
| `/manager/categories` | CategoryAdmin | Filters, dialog, form semantics, hierarchy |
| `/manager/products` | ProductAdmin | Paging, drafts, access restrictions |
| `/manager/products/[id]` | ProductDetails | Variants, image management, publication and permission checks |
| `/manager/inventory` | InventoryPanel | Receipt/adjustment, reports, reconciliation, stock constraints |
| `/manager/orders` | ManagerOrdersPanel | Status filters, authorized records, table overflow |
| `/manager/orders/[id]` | ManagerOrderDetailPanel | Lifecycle constraints, reconciliation, payment state |
| `/manager/delivery` | ManagerDeliveryPanel | Zone changes, transition, cash confirmation, uncertain outcomes |

## S03 stylesheet regression

The Node suite verifies six actual root CSS imports, all 16 original section positions, palette completeness and preserved frozen base snapshots. During S03 a CSS parser compared the original and transformed sections after expanding the palette and merged selector lists; this is static equivalence evidence, not browser evidence. Repeat the following visual checks after installing dependencies and starting the stack.

## Common checks for each route

At 360, 390, 768, 1024 and 1440 CSS px: record screenshots and verify no whole-document horizontal overflow, reachable primary action, usable tables, wrapping, no overlapping fixed UI. At 200% zoom and keyboard-only: check skip link, focus order, visible focus, dialog containment/return and closed drawer exclusion. With assistive technology: check field labels, status/error announcements, non-color-only statuses and current selection. Review actual contrast and reduced motion; include route loading, error, not-found, unauthorized and expired-session states. Compare with approved visual designs (not supplied as acceptance screenshots).

## UI14 regression sequences

1. Guest selects non-default variant and quantity, clicks Add, signs in; product selection is restored without mutation. Review server price/stock and explicitly add. Repeat through registration and verification links; external emailed link in a different tab is a documented limitation. Test invalid/expired storage, unavailable variant and storage denied.
2. In checkout, type a note, open Add address; save an owned address and verify note remains, selected ID changes, old quote is cleared, order remains blocked pending matching new quotes. Edit same address and verify invalidation even when ID remains unchanged. Try server rejection, network failure, outside coverage, close without save and an existing unresolved checkout attempt.
3. Open saved-address edit with throttled response; type before list refresh completes; ensure draft is not overwritten. Check foreign deep link cannot open a record.
4. Verify dialog IDs unique, background cannot be reached, Escape disabled during writes, focus restored when opener survives. Check first-address creation removes opener safely; screen reader and focus recovery still require live testing.

Release **NO-GO** until N15 safety gates, dependency installation, lockfile, lint, typecheck, production build, Docker/PostgreSQL integration, browser tests and explicit cutover approval are satisfied.

## S04 shared frontend regression

Run `npm test` (Node 22.13+) in `web/` and `python scripts/acceptance/acceptance.py --stage source` from the root. S04 adds tests for scope/permission/query isolation, refresh retention policy, access errors, lifecycle guards and native table control variants. Existing phase assertions follow the extracted implementation rather than requiring duplicate source patterns. Browser tests must still exercise rapid filter changes, account switches, permission loss, repeated focus refresh, slow responses, native keyboard submission, validation announcements and pending confirmation. See `history/s04-validation.json` for automated evidence. No React runtime test, production build or browser parity is claimed.

### S05 native TypeScript checks

Run `npm run typecheck:contracts` for all 25 migrated modules and `npm test` for the full dependency-free regression suite. The standalone Next.js configuration pair remains separate. Do not treat this scoped check as full Next.js semantic validation. Full linting is also pending; the explicit dynamic wire aliases may need narrowing for the TypeScript ESLint rules.


### S06 backend regression

Run `cd backend && python -m pytest -q tests/test_shared_backend_helpers.py` for the new helper checks. Run `python -m pytest -q` for the complete backend suite with a disposable `TEST_DATABASE_URL` for PostgreSQL integration. S06 focused post-change tests: 271 passed; complete post-change suite not verified. Frontend `npm test`: 305 passed (two source assertions updated to check the shared HTTP helper and its call sites). Before/after generated OpenAPI documents were identical. Production and browser acceptance remain outstanding.

## S07 test organization

Frontend test filenames now describe functional concerns rather than implementation phases; all existing assertions and test names are retained. The old-to-new filename map is in `history/s07-validation.json`. Backend tests retain their existing names and fixtures; the integration directory is classified at collection. No cases were removed just to reduce file count. CI now runs for backend changes and has a separate complete backend regression job.

## S08 final regression

See `history/s08-validation.json` for current automated evidence. The integration runner now checks a temporary JUnit report: a zero exit with skipped or zero tests does not pass the gate. The report is deleted after inspection; only aggregate status is retained. Exact npm pins must match resolved lock entries, and malformed JSON object shapes are rejected. No integration records were created during S08.
