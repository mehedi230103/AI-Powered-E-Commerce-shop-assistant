# Active roadmap

MVP01–11, N01–14 plus N15 hardening, UI01–14 and Tier 1 source-delivered; production NO-GO. Pause UI15–22 until streamlining and acceptance.

| Part | Scope | Status |
|---|---|---|
| S01 | Legacy separation and rollback-compatible cleanup | Complete |
| S02 | Documentation consolidation and verified archive | Complete |
| S03 | CSS and design system consolidation | Complete (source; visual QA pending) |
| S04 | Shared frontend components and resource hooks | Complete (source; browser QA pending) |
| S05A | Native TypeScript consolidation: 15 helper/cart module pairs and test runner | Complete (scoped strict checks and source regression) |
| S05B | Remaining 10 application contract/session module pairs | Complete (scoped strict checks and source regression) |
| S06 | Backend shared authorization, catalog lookup, inventory validation and HTTP helpers | Source refactor delivered; complete post-refactor backend suite and live acceptance pending |
| S07 | Testing and deployment consolidation | Source implemented; see validation |
| S08 | Full regression and live acceptance | Source acceptance and release-tool hardening delivered; live acceptance blocked (see history/s08-validation.json) |
| S09 | Dependency resolution, real HTTP startup and runtime acceptance | Partial: loopback API and source checks pass; npm registry, live DB and browser blocked (see history/s09-validation.json) |

| S10 | Local setup and full application execution | Setup tooling delivered; full runtime blocked (see history/s10-validation.json) |

| R01 | Shared customer API wire validation and strict unknown boundaries | Implemented; source regression passed |
| R02 | Manager and catalog API wire validation (non-authentication) | Implemented; scoped checks and frontend regression passed |
| R03 | Repeated frontend resource and mutation controllers | Catalog subset implemented; 321 regression tests passed; browser acceptance pending |
| R04 | Backend domain duplication and service boundaries | Focused catalog, order and delivery refactor delivered; see history/r04-validation.json |
| R05 | CSS and component duplication, dead code review | Source refactor delivered; see history/r05-validation.json; visual QA pending |
| R06 | Authentication and session architecture | Implemented; 335 regression tests passed; live cookie and browser acceptance pending |
| R07 | Complex component decomposition | Seven-panel focused refactor delivered; React runtime and browser acceptance pending |
| R08 | Final code complexity audit and regression | Focused corrective refactoring and static complexity review delivered; complete regression and runtime acceptance pending |

| R09 | Deep checkout controller refactoring | Atomic quote/recovery state, shared guarded action runner and preflight safety; source regression passed |
| R10 | Inventory transaction and presentation simplification | Focused source refactoring delivered; live integration pending |
| R11 | AI assistant frontend and backend simplification | Focused simplification delivered; 47 assistant backend and 347 frontend tests passed |
| R12 | Product detail and catalog component simplification | Source refactor delivered; 349 frontend and 340 distinct focused backend tests passed |
| R13 | Backend business-rule and validation consolidation | Focused backend simplification delivered; see changelog |
| R14 | Final dead code elimination and architecture regression | Focused dead-code cleanup delivered; see changelog and validation evidence |
| R15 | Backend architectural layer simplification | Token modules, password policy and Unit of Work dependency consolidated |
| R16 | Service and repository class consolidation | Consolidated five modules and removed the separate checkout repository |
| R17 | Frontend API client simplification | Shared page, quantity and idempotency guards; request wrappers removed |
| R18 | Component and state architecture simplification | Focused simplification delivered; shared modal focus lifecycle, redundant state and wrapper removed |
| R19 | Final dependency and implementation redundancy removal | Focused cleanup delivered; dependencies retained, live build and browser acceptance pending |
| R20 | Structural backend endpoint and schema simplification | Consolidated six modules; API and dependency trees identical |

| R21 | Domain-level catalog and inventory implementation consolidation | Implemented; source regression passed |
| R22 | Authentication and customer-domain consolidation | Six backend modules consolidated; see changelog |
| R23 | Order, checkout and delivery domain consolidation | Six backend modules consolidated; see changelog |
| R24 | Frontend module and implementation consolidation | Eight modules retired; 359 frontend tests and seven source gates passed |
| R25 | Backend model, schema and dependency consolidation | Three modules retired; shared pagination and catalog construction |
| R26 | API endpoint and implementation simplification | Shared pagination, cookie, origin, cache and replay handling; source regression passed |
| R27 | Deep service logic simplification | Shared rollback, verification staging and address audit; full non-integration regression passed |
| R28 | Deep repository and query simplification | Shared filtered pagination, address ownership query and knowledge ranking; SQL equivalence and source regression passed |
| R29 | Frontend executable-code simplification | Consolidated editor state, verification lifecycle and repeated validation; 363 frontend tests and seven source gates passed |
| R30 | Final targeted duplication and complexity review | Implemented; final refactoring baseline, see changelog; live release acceptance outstanding |

| F01 | Complete local application execution | Partial: live API smoke passed; database readiness and frontend startup blocked; Compose readiness gate corrected |
| F02 | Authentication and account verification | Pending full-stack F01 |

R30 closes the current refactoring series. The next development priority is demonstrating existing workflows on a disposable local stack, addressing verified runtime defects only. Runtime acceptance remains a separate release requirement; do not expand setup tooling solely to address missing local infrastructure.

One cumulative ZIP per part. Preserve features, permissions, transaction safety, DB contracts and rollback. No seed data. File/line targets advisory; correctness and readability first.

S08 does not authorize production. Complete the outstanding build, integration, browser, rollback and operational gates before resuming supplemental UI phases or approving cutover.
