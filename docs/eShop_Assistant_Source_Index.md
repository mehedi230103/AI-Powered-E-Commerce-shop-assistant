# eShop Assistant — Active source navigation index

Generated from `eShop_Assistant_Organized.zip`. Paths and line numbers refer to this snapshot. Python declarations are parsed using AST; TypeScript declarations are identified by a conservative line pattern (not a full call graph). CSS entries list representative selectors. This index excludes tests, migrations, deployment files and archived source.

**232 active application files.**

## `backend/app/__init__.py`

1 lines. eShop Assistant FastAPI application package.


## `backend/app/api/__init__.py`

1 lines. API package.


## `backend/app/api/v1/__init__.py`

1 lines. Version 1 API package.


## `backend/app/api/v1/endpoints/__init__.py`

1 lines. Version 1 endpoint modules.


## `backend/app/api/v1/endpoints/authentication.py`

533 lines. Customer and staff login endpoints.

- L73–98: `register_customer()`
- L107–129: `verify_customer_email()`
- L142–162: `resend_customer_email_verification()`
- L165–180: `_set_login_response()`
- L193–217: `forgot_password()`
- L229–256: `reset_password()`
- L269–294: `accept_staff_invitation()`
- L307–329: `customer_login()`
- L342–364: `staff_login()`
- L367–379: `_set_refresh_cookie()`
- L392–437: `refresh_session()`
- L450–460: `current_permissions()`
- L472–477: `current_account()`
- L490–505: `logout_current_session()`
- L517–533: `logout_all_sessions()`

## `backend/app/api/v1/endpoints/authentication_audit.py`

87 lines. Super Admin-only, paginated authentication security-event history.

- L40–87: `list_authentication_events()`

## `backend/app/api/v1/endpoints/catalog.py`

225 lines. Public, read-only product catalog endpoints.

- L32–35: `_category_reference()`
- L38–43: `_category_item()`
- L46–86: `_product_response()`
- L98–109: `list_categories()`
- L121–133: `get_category()`
- L146–194: `list_products()`
- L206–225: `get_product()`

## `backend/app/api/v1/endpoints/catalog_admin_categories.py`

84 lines. Authenticated administrative category management (Phase 8 Part 2).

- L34–51: `list_admin_categories()`
- L55–61: `get_admin_category()`
- L65–71: `create_admin_category()`
- L75–84: `update_admin_category()`

## `backend/app/api/v1/endpoints/catalog_admin_images.py`

115 lines. Phase 8.5: authenticated media administration and gated image retrieval.

- L28–29: class `ImageResponse`
- L32–33: class `ImageListResponse`
- L36–41: `_read()`
- L45–49: `list_images()`
- L53–80: `upload_image()`
- L84–91: `patch_image()`
- L95–99: `delete_image()`
- L103–108: `admin_image_content()`
- L112–115: `public_image_content()`

## `backend/app/api/v1/endpoints/catalog_admin_products.py`

96 lines. Phase 8 Part 3: authenticated product metadata and publication endpoints.

- L32–50: `list_admin_products()`
- L54–60: `get_admin_product()`
- L64–70: `create_admin_product()`
- L74–83: `update_admin_product()`
- L87–96: `update_admin_product_availability()`

## `backend/app/api/v1/endpoints/catalog_admin_variants.py`

73 lines. Phase 8.4: authenticated, product-scoped variant administration.

- L30–31: class `VariantResponse`
- L34–35: class `VariantListResponse`
- L39–43: `list_variants()`
- L47–52: `get_variant()`
- L56–62: `create_variant()`
- L66–73: `update_variant()`

## `backend/app/api/v1/endpoints/customer_account.py`

183 lines. Authenticated customer account and profile endpoints.

- L48–55: `get_my_customer_profile()`
- L70–84: `update_my_customer_profile()`
- L104–137: `request_my_email_change()`
- L150–183: `verify_my_email_change()`

## `backend/app/api/v1/endpoints/customer_addresses.py`

234 lines. Authenticated customer saved-address endpoints.

- L47–67: `list_my_addresses()`
- L70–79: `_serviceability_response()`
- L92–100: `check_draft_address_serviceability()`
- L113–123: `check_saved_address_serviceability()`
- L135–143: `get_my_address()`
- L157–166: `create_my_address()`
- L179–190: `update_my_address()`
- L204–211: `delete_my_address()`
- L224–234: `select_my_default_address()`

## `backend/app/api/v1/endpoints/customer_assistant.py`

88 lines. Customer-owned AI assistant and conversation-history endpoints.

- L40–49: `send_customer_assistant_message()`
- L56–62: `list_customer_assistant_conversations()`
- L69–74: `get_customer_assistant_conversation()`
- L81–88: `delete_customer_assistant_conversation()`

## `backend/app/api/v1/endpoints/customer_cart.py`

71 lines. MVP-01 customer-owned cart HTTP endpoints.

- L24–27: `get_my_cart()`
- L31–34: `get_my_cart_quote()`
- L38–44: `get_my_cart_delivery_quote()`
- L48–54: `upsert_my_cart_item()`
- L58–64: `delete_my_cart_item()`
- L68–71: `clear_my_cart()`

## `backend/app/api/v1/endpoints/health.py`

32 lines. Process liveness and dependency readiness endpoints.

- L18–20: `liveness()`
- L24–32: `readiness()`

## `backend/app/api/v1/endpoints/inventory_reporting.py`

145 lines. Staff-only stock receipts, corrections and inventory reporting endpoints.

- L43–53: `receive_stock()`
- L58–66: `adjust_stock()`
- L70–77: `change_batch_status()`
- L80–84: `get_availability()`
- L88–96: `list_batches()`
- L100–104: `get_batch()`
- L108–121: `list_movements()`
- L125–134: `list_alerts()`
- L138–145: `reconciliation()`

## `backend/app/api/v1/endpoints/orders.py`

284 lines. Customer orders, COD checkout and manager order and delivery endpoints.

- L79–92: `list_my_orders()`
- L96–102: `get_my_order()`
- L106–127: `get_my_order_tracking()`
- L131–139: `cancel_my_order()`
- L143–159: `list_admin_orders()`
- L163–169: `get_admin_order()`
- L173–184: `update_admin_order_status()`
- L188–198: `cancel_admin_order()`
- L206–212: `checkout_cod()`
- L221–228: `_zone_read()`
- L232–237: `list_delivery_zones()`
- L241–253: `update_delivery_zone()`
- L257–269: `list_delivery_queue()`
- L273–284: `update_delivery_order_status()`

## `backend/app/api/v1/endpoints/session_management.py`

141 lines. Authenticated users' own session history and session-revocation endpoints.

- L27–32: `_status()`
- L44–84: `list_my_sessions()`
- L93–111: `revoke_other_sessions()`
- L123–141: `revoke_one_session()`

## `backend/app/api/v1/endpoints/staff.py`

236 lines. Super Admin-only staff account administration endpoints.

- L42–45: `_require_invitation_delivery()`
- L57–79: `list_staff()`
- L93–123: `create_staff()`
- L135–161: `update_staff_role()`
- L173–197: `update_staff_status()`
- L210–236: `resend_staff_invitation()`

## `backend/app/api/v1/http_helpers.py`

69 lines. Shared HTTP response, pagination and authentication-cookie helpers.

- L12–14: `private_response()`
- L17–19: `no_store_response()`
- L22–25: `idempotent_write_response()`
- L28–35: `direct_peer_ip()`
- L38–43: `pagination_meta()`
- L46–56: `validate_request_origin()`
- L59–68: `clear_refresh_cookie()`

## `backend/app/api/v1/router.py`

44 lines. Version 1 API router.


## `backend/app/core/__init__.py`

1 lines. Application configuration and cross-cutting concerns.


## `backend/app/core/config.py`

225 lines. Typed application settings loaded from environment variables.

- L17–219: class `Settings`
  - L99–105: `validate_api_prefix()`
  - L109–120: `parse_cors_origins()`
  - L124–128: `normalize_currency_code()`
  - L132–137: `normalize_log_level()`
  - L140–214: `validate_runtime_safety()`
  - L217–219: `docs_enabled()`
- L223–225: `get_settings()`

## `backend/app/core/exceptions.py`

190 lines. Application-level exception types and safe HTTP error handlers.

- L19–36: class `AppError`
  - L22–36: `__init__()`
- L39–40: `_request_id()`
- L43–56: `_customer_private_headers()`
- L59–69: `_error_payload()`
- L72–84: `app_error_handler()`
- L87–103: `http_error_handler()`
- L106–128: `validation_error_handler()`
- L131–143: `unhandled_error_handler()`
- L146–190: `database_error_handler()`

## `backend/app/core/logging.py`

21 lines. Central logging configuration.

- L6–21: `configure_logging()`

## `backend/app/db/__init__.py`

1 lines. Database infrastructure.


## `backend/app/db/base.py`

18 lines. Shared SQLAlchemy declarative base and deterministic constraint naming.

- L15–18: class `Base`

## `backend/app/db/session.py`

58 lines. Lazy SQLAlchemy engine and request-scoped database sessions.

- L16–25: `get_engine()`
- L29–36: `get_session_factory()`
- L39–50: `get_db()`
- L53–58: `dispose_engine()`

## `backend/app/db/unit_of_work.py`

90 lines. Explicit transaction boundary for a group of repository operations.

- L28–90: class `SqlAlchemyUnitOfWork`
  - L36–60: `__init__()`
  - L63–64: `committed()`
  - L66–74: `commit()`
  - L76–78: `rollback()`
  - L80–82: `flush()`
  - L84–85: `__enter__()`
  - L87–90: `__exit__()`

## `backend/app/dependencies/__init__.py`

1 lines. FastAPI dependency providers.


## `backend/app/dependencies/authentication.py`

36 lines. FastAPI dependencies for validating persisted bearer sessions.

- L17–36: `get_current_principal()`

## `backend/app/dependencies/authorization.py`

45 lines. Reusable permission dependencies for protected FastAPI endpoints.

- L18–30: `require_permissions()`
- L33–45: `require_any_permission()`

## `backend/app/dependencies/services.py`

256 lines. FastAPI dependency providers for application services.

- L42–44: `get_unit_of_work()`
- L47–50: `get_inventory_reporting_service()`
- L53–56: `get_inventory_adjustment_service()`
- L59–62: `get_inventory_receiving_service()`
- L65–71: `get_product_image_administration_service()`
- L74–77: `get_variant_administration_service()`
- L80–83: `get_product_administration_service()`
- L86–89: `get_category_administration_service()`
- L92–95: `get_catalog_service()`
- L98–103: `get_customer_assistant_service()`
- L106–109: `get_customer_cart_service()`
- L112–113: `get_cod_checkout_service()`
- L116–119: `get_customer_order_service()`
- L122–125: `get_order_management_service()`
- L127–130: `get_delivery_configuration_service()`
- L133–139: `get_customer_address_service()`
- L142–145: `get_customer_profile_service()`
- L148–160: `get_customer_email_change_service()`
- L163–181: `get_login_service()`
- L184–189: `get_refresh_service()`
- L192–197: `get_session_service()`
- L200–210: `get_customer_registration_service()`
- L214–224: `get_password_recovery_service()`
- L227–237: `get_staff_administration_service()`
- L240–256: `get_rate_limit_service()`

## `backend/app/main.py`

100 lines. FastAPI application factory and ASGI entry point.

- L30–35: `application_lifespan()`
- L38–97: `create_app()`

## `backend/app/middleware/__init__.py`

1 lines. ASGI middleware.


## `backend/app/middleware/request_id.py`

25 lines. Request correlation ID middleware.

- L15–25: class `RequestIDMiddleware`
  - L18–25: `dispatch()`

## `backend/app/models/__init__.py`

89 lines. Import all SQLAlchemy models so declarative metadata is complete.


## `backend/app/models/ai.py`

181 lines. Knowledge-base content and AI operational trace ORM mappings.

- L17–30: class `KnowledgeArticle`
- L33–59: class `AIRun`
- L62–81: class `AIRunStep`
- L84–99: class `AISuggestion`
- L102–113: class `AIApproval`
- L116–137: class `AIConversation`
- L140–160: class `AIConversationMessage`
- L163–181: class `CustomerAIUsage`

## `backend/app/models/audit.py`

42 lines. Application audit trail and store setting ORM mappings.

- L16–33: class `AuditLog`
- L36–42: class `StoreSetting`

## `backend/app/models/catalog.py`

133 lines. Grocery categories, products, variants and product-image mappings.

- L18–39: class `Category`
- L42–75: class `Product`
- L78–113: class `ProductVariant`
- L116–131: class `ProductImage`

## `backend/app/models/commerce.py`

250 lines. Cart, coupon, order and payment ORM mappings.

- L19–33: class `Cart`
- L36–51: class `CartItem`
- L54–83: class `Coupon`
- L86–143: class `Order`
- L146–174: class `OrderItem`
- L177–202: class `PaymentTransaction`
- L205–217: class `OrderStatusHistory`
- L220–234: class `CouponRedemption`
- L237–250: class `CheckoutRequest`

## `backend/app/models/delivery.py`

115 lines. Customer address and delivery-zone/slot ORM mappings.

- L15–37: class `CustomerAddress`
- L40–58: class `DeliveryZone`
- L61–93: class `DeliveryZoneCoverage`
- L96–105: class `DeliverySlot`
- L108–113: class `DeliveryZoneSlot`

## `backend/app/models/email_outbox.py`

76 lines. Encrypted, durable outbound-email queue ORM mapping.

- L24–76: class `EmailOutboxMessage`

## `backend/app/models/identity.py`

275 lines. Identity, user and persisted-session ORM mappings.

- L28–68: class `User`
- L71–82: class `PasswordResetToken`
- L85–114: class `UserSession`
- L117–141: class `UserSessionRefreshToken`
- L148–171: class `EmailVerificationToken`
- L173–207: class `StaffInvitation`
- L211–252: class `CustomerEmailChangeRequest`
- L255–275: class `AuthRateLimitBucket`

## `backend/app/models/inventory.py`

153 lines. Batch inventory, stock movements, order allocations and reservations.

- L19–43: class `InventoryBatch`
- L46–72: class `InventoryMovement`
- L75–88: class `OrderItemBatch`
- L91–113: class `InventoryReservation`
- L118–153: class `InventoryOperationRequest`

## `backend/app/models/support.py`

91 lines. Customer-support tickets, messages, attachments and events.

- L16–40: class `SupportTicket`
- L43–58: class `TicketMessage`
- L61–74: class `TicketAttachment`
- L77–89: class `TicketEvent`

## `backend/app/models/views.py`

34 lines. Read-only mappings for PostgreSQL views (excluded from Alembic table metadata).

- L13–14: class `_ViewBase`
- L17–34: class `VariantInventoryAvailability`

## `backend/app/repositories/__init__.py`

18 lines. Persistence repositories grouped by business domain.


## `backend/app/repositories/audit.py`

38 lines. Read-only repository operations for restricted authentication audit history.

- L14–38: class `AuditLogRepository`
  - L15–16: `__init__()`
  - L18–38: `list_authentication_events()`

## `backend/app/repositories/base.py`

73 lines. Small, explicit SQLAlchemy repository primitives.

- L20–73: class `BaseRepository`
  - L23–25: `__init__()`
  - L27–29: `get()`
  - L31–34: `add()`
  - L36–38: `delete()`
  - L40–42: `flush()`
  - L44–47: `count()`
  - L49–54: `_filtered_page()`
  - L56–68: `list_all()`
  - L70–73: `refresh()`

## `backend/app/repositories/cart.py`

73 lines. Customer-owned active cart persistence; caller supplies authenticated user ID only.

- L15–73: class `CartRepository`
  - L16–17: `__init__()`
  - L20–23: `_items_option()`
  - L25–33: `get_active()`
  - L35–40: `get_variant()`
  - L42–49: `get_available_quantities()`
  - L51–55: `create()`
  - L57–61: `add_line()`
  - L63–65: `set_quantity()`
  - L67–69: `remove_line()`
  - L71–73: `clear()`

## `backend/app/repositories/catalog.py`

411 lines. Public and privileged catalog query repositories.

- L18–27: `public_product_filters()`
- L30–32: `_literal_search()`
- L35–132: class `CategoryRepository`
  - L36–37: `__init__()`
  - L39–41: `lock_hierarchy()`
  - L43–46: `get_for_update()`
  - L48–49: `get_by_slug()`
  - L51–72: `list_admin()`
  - L74–77: `get_children()`
  - L79–84: `get_active_by_slug()`
  - L86–92: `list_active()`
  - L94–116: `list_active_with_product_counts()`
  - L118–124: `list_active_children()`
  - L126–132: `count_active_products()`
- L135–346: class `ProductRepository`
  - L136–137: `__init__()`
  - L139–145: `lock_catalog_writes()`
  - L148–153: `_admin_options()`
  - L155–159: `get_admin_detail()`
  - L161–162: `get_by_slug()`
  - L164–188: `list_admin()`
  - L191–196: `_detail_options()`
  - L199–200: `_public_product_statement()`
  - L202–208: `get_active_by_slug()`
  - L211–256: `_apply_filters()`
  - L259–268: `_price_expression()`
  - L270–313: `list_active()`
  - L315–334: `count_active()`
  - L336–346: `get_available_quantities()`
- L349–381: class `ProductVariantRepository`
  - L350–351: `__init__()`
  - L353–358: `list_for_product()`
  - L360–364: `get_for_product()`
  - L366–372: `get_conflicting_sku()`
  - L374–381: `get_conflicting_barcode()`
- L384–411: class `ProductImageRepository`
  - L385–386: `__init__()`
  - L388–392: `list_for_product()`
  - L394–397: `get_for_product()`
  - L399–403: `get_public_image()`
  - L405–408: `count_key_references()`
  - L410–411: `all_managed_keys()`

## `backend/app/repositories/customer_assistant.py`

157 lines. Customer-owned assistant conversation and usage persistence.

- L15–157: class `CustomerAssistantRepository`
  - L16–17: `__init__()`
  - L19–59: `consume_usage()`
  - L61–65: `lock_customer()`
  - L67–78: `create_conversation()`
  - L80–89: `get_owned_conversation()`
  - L91–95: `count_conversations()`
  - L97–114: `list_conversations()`
  - L116–120: `count_messages()`
  - L122–132: `list_messages()`
  - L134–150: `append_message()`
  - L152–157: `delete_owned_conversation()`

## `backend/app/repositories/delivery.py`

167 lines. Customer-owned delivery address persistence queries.

- L12–90: class `CustomerAddressRepository`
  - L15–16: `__init__()`
  - L18–33: `list_for_customer()`
  - L35–39: `get_owned_by_id()`
  - L42–43: `_owned_statement()`
  - L45–51: `count_for_customer()`
  - L53–61: `get_owned_by_id_for_update()`
  - L63–69: `clear_default_for_customer()`
  - L71–90: `get_newest_other_owned_for_update()`
- L93–122: class `DeliveryZoneCoverageRepository`
  - L96–97: `__init__()`
  - L99–110: `list_active_for_city()`
  - L112–122: `has_any_active_coverage()`
- L125–167: class `DeliveryZoneRepository`
  - L126–127: `__init__()`
  - L129–143: `list_for_management()`
  - L145–151: `get_active_by_id()`
  - L153–159: `active_coverage_count()`
  - L161–167: `get_for_update()`

## `backend/app/repositories/email_outbox.py`

154 lines. Transactional claiming and state transitions for outbound email messages.

- L16–24: class `ClaimedEmail`
- L27–154: class `EmailOutboxRepository`
  - L30–31: `__init__()`
  - L33–93: `claim_due()`
  - L95–119: `mark_sent()`
  - L121–154: `mark_failed()`

## `backend/app/repositories/identity.py`

424 lines. User and persisted-session repositories.

- L27–34: `_token_by_hash()`
- L37–43: `_invalidate_tokens()`
- L46–191: class `UserRepository`
  - L47–48: `__init__()`
  - L50–53: `get_by_email()`
  - L55–66: `lock_email_address()`
  - L68–71: `get_by_username()`
  - L73–87: `get_by_login_identifier()`
  - L89–91: `get_active_by_id()`
  - L93–100: `get_active_customer_by_id()`
  - L103–106: `_active_customer_statement()`
  - L108–111: `get_active_customer_by_id_for_update()`
  - L113–120: `get_by_email_for_update()`
  - L122–129: `get_by_id_for_update()`
  - L131–142: `get_staff_by_id_for_update()`
  - L144–152: `lock_staff_administration()`
  - L154–158: `count_active_super_admins()`
  - L160–162: `count_super_admins()`
  - L164–191: `list_staff()`
- L194–205: class `PasswordResetTokenRepository`
  - L195–196: `__init__()`
  - L198–199: `get_by_hash()`
  - L201–202: `get_by_hash_for_update()`
  - L204–205: `invalidate_active_for_user()`
- L208–303: class `UserSessionRepository`
  - L209–210: `__init__()`
  - L212–219: `get_by_token_hash_for_update()`
  - L221–223: `get_by_id_for_update()`
  - L225–237: `get_access_context()`
  - L239–260: `list_for_user()`
  - L262–270: `get_owned_by_id_for_update()`
  - L272–292: `revoke_other_active_for_user()`
  - L294–303: `revoke_all_active_for_user()`
- L306–311: class `UserSessionRefreshTokenRepository`
  - L307–308: `__init__()`
  - L310–311: `get_by_hash_for_update()`
- L314–328: class `EmailVerificationTokenRepository`
  - L315–316: `__init__()`
  - L318–319: `get_by_hash()`
  - L321–322: `get_by_hash_for_update()`
  - L324–328: `invalidate_active_for_user()`
- L331–367: class `StaffInvitationRepository`
  - L332–333: `__init__()`
  - L335–336: `get_by_hash()`
  - L338–339: `get_by_hash_for_update()`
  - L341–350: `revoke_pending_for_user()`
  - L352–363: `has_pending_for_user()`
  - L365–367: `has_invitation_history()`
- L370–424: class `CustomerEmailChangeRequestRepository`
  - L373–374: `__init__()`
  - L376–377: `get_by_hash()`
  - L379–380: `get_by_hash_for_update()`
  - L382–396: `get_pending_by_email_for_update()`
  - L398–409: `revoke_expired_for_email()`
  - L411–424: `revoke_pending_for_user()`

## `backend/app/repositories/inventory.py`

139 lines. Batch inventory reads, writes, and transaction-safe reservation allocations.

- L11–69: class `InventoryWriteRepository`
  - L14–15: `__init__()`
  - L17–21: `lock_variant()`
  - L23–24: `db_today()`
  - L26–27: `db_now()`
  - L29–35: `get_conflicting_batch_code()`
  - L37–39: `find_batch_variant_id()`
  - L41–44: `lock_batch()`
  - L46–52: `active_reserved_quantity()`
  - L54–60: `get_operation()`
  - L62–63: `add_batch()`
  - L65–66: `add_movement()`
  - L68–69: `add_operation()`
- L72–139: class `InventoryAllocationRepository`
  - L80–81: `__init__()`
  - L83–85: `get_item()`
  - L87–89: `lock_order()`
  - L91–96: `candidate_batch_ids()`
  - L98–102: `item_reservations()`
  - L104–105: `lock_item_reservations()`
  - L107–111: `item_allocations()`
  - L113–131: `due_reservation_candidates()`
  - L133–136: `lock_reservation()`
  - L138–139: `add()`

## `backend/app/repositories/inventory_reporting.py`

157 lines. Read-only, bounded inventory reporting queries (Phase 9.5).

- L19–157: class `InventoryReportingRepository`
  - L20–21: `__init__()`
  - L23–24: `variant()`
  - L26–27: `batch()`
  - L29–30: `availability()`
  - L32–33: `db_today()`
  - L36–40: `_page()`
  - L42–46: `_model_page()`
  - L48–56: `batches()`
  - L58–76: `movements()`
  - L78–116: `alerts()`
  - L118–157: `reconciliation()`

## `backend/app/repositories/knowledge.py`

38 lines. Read-only repository for published customer-facing knowledge articles.

- L12–38: class `KnowledgeArticleRepository`
  - L13–14: `__init__()`
  - L16–38: `search_published()`

## `backend/app/repositories/orders.py`

137 lines. Order query and locking repositories with explicit ownership filters.

- L16–137: class `OrderRepository`
  - L17–18: `__init__()`
  - L21–22: `_detail_options()`
  - L24–28: `_get_detail()`
  - L30–31: `get_for_customer()`
  - L33–39: `get_for_customer_by_order_number()`
  - L41–42: `get_for_customer_for_update()`
  - L44–45: `get_for_manager()`
  - L47–48: `get_for_update()`
  - L50–65: `list_for_customer()`
  - L67–70: `count_for_customer()`
  - L72–83: `list_for_manager()`
  - L85–98: `pending_expiry_candidates()`
  - L100–110: `list_for_delivery_queue()`
  - L112–115: `_page()`
  - L117–121: `get_request()`
  - L123–126: `lock_delivery_zone()`
  - L128–130: `lock_category()`
  - L132–134: `lock_product()`
  - L136–137: `add_receipt()`

## `backend/app/schemas/__init__.py`

1 lines. Shared API schemas.


## `backend/app/schemas/assistant.py`

103 lines. Customer AI shopping-assistant request and response contracts.

- L12–24: class `CustomerAssistantMessageRequest`
  - L20–24: `normalize_message()`
- L27–33: class `AssistantProductVariantRead`
- L36–43: class `AssistantProductRead`
- L46–49: class `AssistantKnowledgeSourceRead`
- L52–58: class `AssistantOrderRead`
- L61–74: class `CustomerAssistantMessageResponse`
- L77–83: class `AssistantConversationSummary`
- L86–92: class `AssistantConversationMessageRead`
- L95–99: class `AssistantConversationListResponse`
- L102–103: class `AssistantConversationDetailResponse`

## `backend/app/schemas/authentication.py`

241 lines. Authentication, registration, recovery and session API contracts.

- L11–15: class `CustomerLoginRequest`
- L18–30: class `StaffLoginRequest`
  - L26–30: `normalize_username()`
- L33–39: class `AuthenticatedUserRead`
- L42–47: class `LoginData`
- L50–51: class `LoginResponse`
- L54–58: class `RefreshData`
- L61–62: class `RefreshResponse`
- L65–68: class `CurrentUserResponse`
- L74–78: class `CurrentPermissionsData`
- L81–82: class `CurrentPermissionsResponse`
- L88–101: class `SessionHistoryItem`
- L104–105: class `SessionPaginationMeta`
- L108–110: class `SessionHistoryData`
- L113–114: class `SessionHistoryResponse`
- L117–119: class `SessionRevocationData`
- L122–123: class `SessionRevocationResponse`
- L126–135: class `AuthenticationAuditEventRead`
- L138–139: class `AuthenticationAuditPagination`
- L142–144: class `AuthenticationAuditListData`
- L147–148: class `AuthenticationAuditListResponse`
- L151–179: class `CustomerRegistrationRequest`
  - L161–165: `normalize_full_name()`
  - L169–173: `normalize_phone()`
  - L177–179: `reject_whitespace_password()`
- L182–185: class `EmailVerificationRequest`
- L188–191: class `ResendEmailVerificationRequest`
- L194–195: class `GenericRegistrationData`
- L198–199: class `GenericRegistrationResponse`
- L202–203: class `EmailVerificationData`
- L206–207: class `EmailVerificationResponse`
- L210–213: class `ForgotPasswordRequest`
- L216–233: class `ResetPasswordRequest`
  - L225–227: `validate_password_encoding()`
  - L230–233: `passwords_must_match()`
- L236–237: class `PasswordRecoveryMessageData`
- L240–241: class `PasswordRecoveryMessageResponse`

## `backend/app/schemas/cart_coupon_contracts.py`

299 lines. Customer cart API contracts (MVP-01), plus deferred coupon contract models.

- L24–57: class `_Contract`
  - L29–33: `exact_quantity_input()`
  - L39–42: `exact_money_input()`
  - L46–49: `timezone_aware_window()`
  - L53–57: `normalize_coupon_code()`
- L60–63: class `CartItemUpsertRequest`
- L66–88: class `CartItemRead`
  - L82–88: `authoritative_line_invariants()`
- L91–119: class `CartRead`
  - L104–107: `priced_at_must_have_timezone()`
  - L110–119: `validate_empty_cart()`
- L128–141: class `CartQuoteBlocker`
  - L138–141: `require_line_id_for_line_blockers()`
- L144–164: class `CartQuoteRead`
  - L154–164: `checkout_readiness_consistent()`
- L167–187: class `CouponCreateRequest`
  - L182–187: `validate_discount_and_window()`
- L190–222: class `CouponUpdateRequest`
  - L206–211: `reject_non_nullable_nulls()`
  - L214–222: `validate_supplied_values()`
- L225–243: class `CouponAdminRead`
- L246–249: class `CouponListQuery`
- L252–258: class `CouponAdminListRead`
- L261–264: class `CouponPreviewRequest`
- L267–299: class `CouponPreviewRead`
  - L280–283: `quoted_at_timezone()`
  - L286–299: `quote_invariants()`

## `backend/app/schemas/catalog.py`

97 lines. Pydantic contracts for the public grocery catalog API.

- L10–16: class `CategoryReference`
- L19–23: class `CategoryListItem`
- L26–27: class `CategoryDetailData`
- L30–31: class `CategoryListResponse`
- L34–35: class `CategoryDetailResponse`
- L38–47: class `ProductImageRead`
- L50–62: class `ProductVariantRead`
- L65–79: class `ProductRead`
- L82–88: class `PaginationMeta`
- L91–93: class `ProductListResponse`
- L96–97: class `ProductDetailResponse`

## `backend/app/schemas/catalog_admin.py`

270 lines. Administrative catalog request and response contracts.

- L15–28: class `CategoryAdminRead`
- L31–32: class `CategoryAdminResponse`
- L35–37: class `CategoryAdminListResponse`
- L40–46: class `ProductAdminCategory`
- L49–67: class `ProductAdminVariant`
- L70–80: class `ProductAdminImage`
- L83–103: class `ProductAdminRead`
- L106–107: class `ProductAdminResponse`
- L110–112: class `ProductAdminListResponse`
- L123–149: class `_StrictRequest`
  - L128–132: `normalize_name()`
  - L136–139: `validate_slug()`
  - L143–149: `normalize_identifier()`
- L152–164: class `_PatchRequest`
  - L159–164: `reject_null_for_non_nullable_fields()`
- L167–175: class `CategoryCreateRequest`
- L178–187: class `CategoryUpdateRequest`
- L190–201: class `ProductCreateRequest`
- L204–216: class `ProductUpdateRequest`
- L219–220: class `ProductAvailabilityUpdateRequest`
- L223–245: class `VariantCreateRequest`
  - L238–245: `validate_package_and_price()`
- L248–262: class `VariantUpdateRequest`
- L265–270: class `ProductImageMetadataUpdateRequest`

## `backend/app/schemas/customer_profile.py`

116 lines. Request and response contracts for the authenticated customer's profile.

- L11–23: class `CustomerProfileRead`
- L26–78: class `CustomerProfileUpdateRequest`
  - L41–49: `normalize_full_name()`
  - L53–72: `normalize_phone()`
  - L75–78: `require_at_least_one_change()`
- L81–82: class `CustomerProfileResponse`
- L85–91: class `CustomerEmailChangeStartRequest`
- L94–99: class `CustomerEmailChangeVerifyRequest`
- L102–103: class `CustomerEmailChangeAcceptedData`
- L106–107: class `CustomerEmailChangeAcceptedResponse`
- L110–112: class `CustomerEmailChangeVerifiedData`
- L115–116: class `CustomerEmailChangeVerifiedResponse`

## `backend/app/schemas/delivery.py`

367 lines. MVP 05 delivery pricing, tracking and manager operations contracts.

- L15–18: class `DeliveryZoneQuoteRead`
- L21–55: class `CustomerCartDeliveryQuoteRead`
  - L43–55: `validate_quote()`
- L58–69: class `DeliveryZoneAdminRead`
- L72–73: class `DeliveryZoneAdminListResponse`
- L76–78: class `DeliveryZoneAdminResponse`
- L81–109: class `DeliveryZonePriceUpdateRequest`
  - L91–94: `exact_money_input()`
  - L98–103: `reject_null_non_nullable_values()`
  - L106–109: `require_changes()`
- L112–118: class `OrderTrackingEventRead`
- L121–134: class `OrderTrackingRead`
- L137–138: class `OrderTrackingResponse`
- L141–157: class `DeliveryQueueItemRead`
- L160–162: class `DeliveryQueueResponse`
- L165–186: class `ManagerDeliveryStatusUpdateRequest`
  - L174–178: `normalize_note()`
  - L181–186: `validate_cash_collection()`
- L189–206: class `CustomerAddressRead`
- L209–210: class `CustomerAddressPagination`
- L213–215: class `CustomerAddressListResponse`
- L218–219: class `CustomerAddressDetailResponse`
- L222–289: class `CustomerAddressCreateRequest`
  - L240–246: `normalize_required_text()`
  - L250–256: `normalize_optional_text()`
  - L260–269: `normalize_phone()`
  - L273–276: `validate_postal_code()`
  - L280–289: `normalize_instructions()`
- L292–319: class `CustomerAddressUpdateRequest`
  - L308–319: `disallow_default_and_empty()`
- L322–351: class `CustomerAddressServiceabilityCheckRequest`
  - L333–334: `validate_city()`
  - L338–339: `validate_optional()`
  - L343–344: `validate_postal()`
  - L348–351: `reject_control_characters()`
- L354–357: class `DeliveryZonePublicRead`
- L360–363: class `CustomerAddressServiceabilityRead`
- L366–367: class `CustomerAddressServiceabilityResponse`

## `backend/app/schemas/health.py`

19 lines. Health endpoint response schemas.

- L8–10: class `LivenessResponse`
- L13–14: class `ReadinessChecks`
- L17–19: class `ReadinessResponse`

## `backend/app/schemas/inventory_contracts.py`

298 lines. Inventory request/response contracts for Phases 9.1–9.4.

- L39–48: class `_InventoryContract`
  - L44–48: `reject_binary_floats()`
- L51–78: class `StockReceiptRequest`
  - L62–68: `normalize_batch_code()`
  - L72–78: `clean_supplier_reference()`
- L81–100: class `StockAdjustmentRequest`
  - L90–94: `clean_reason()`
  - L97–100: `signed_delta()`
- L103–115: class `BatchStatusChangeRequest`
  - L111–115: `clean_reason()`
- L118–123: class `StockReservationCommand`
- L126–130: class `ReservationCloseCommand`
- L133–139: class `InventoryBatchListQuery`
- L142–156: class `InventoryMovementListQuery`
  - L153–156: `check_date_range()`
- L159–173: class `InventoryBatchRead`
- L176–199: class `InventoryMovementRead`
  - L196–199: `nonzero_delta()`
- L202–211: class `InventoryAvailabilityRead`
- L214–219: class `StockReceiptResult`
- L222–223: class `StockReceiptResponse`
- L226–231: class `StockAdjustmentResult`
- L234–235: class `StockAdjustmentResponse`
- L238–242: class `BatchStatusChangeResult`
- L245–246: class `BatchStatusChangeResponse`
- L249–250: class `InventoryBatchResponse`
- L253–255: class `InventoryBatchPage`
- L258–259: class `InventoryAvailabilityResponse`
- L262–264: class `InventoryMovementPage`
- L267–274: class `InventoryAlertRead`
- L277–279: class `InventoryAlertPage`
- L282–293: class `InventoryReconciliationRead`
- L296–298: class `InventoryReconciliationPage`

## `backend/app/schemas/orders.py`

192 lines. Customer and manager order and COD checkout API contracts.

- L18–29: class `OrderItemRead`
- L32–38: class `OrderStatusHistoryRead`
- L41–57: class `OrderSummaryRead`
- L60–73: class `CustomerOrderDetailRead`
- L76–77: class `AdminOrderSummaryRead`
- L80–93: class `AdminOrderDetailRead`
- L96–98: class `OrderPageResponse`
- L101–103: class `AdminOrderPageResponse`
- L106–108: class `CustomerOrderResponse`
- L111–113: class `AdminOrderResponse`
- L116–137: class `ManagerOrderStatusUpdateRequest`
  - L125–129: `normalize_note()`
  - L132–137: `validate_cod_collection()`
- L140–151: class `ManagerOrderCancelRequest`
  - L147–151: `normalize_reason()`
- L154–165: class `CODCheckoutRequest`
  - L161–165: `clean_note()`
- L167–175: class `CheckoutOrderItemRead`
- L177–192: class `CODCheckoutResponse`

## `backend/app/schemas/staff.py`

138 lines. Contracts for Super Admin staff-account administration.

- L16–52: class `StaffCreateRequest`
  - L27–31: `normalize_full_name()`
  - L35–39: `normalize_username()`
  - L43–44: `normalize_email()`
  - L48–52: `normalize_phone()`
- L55–58: class `StaffRoleUpdateRequest`
- L61–64: class `StaffStatusUpdateRequest`
- L67–84: class `StaffInvitationAcceptRequest`
  - L76–78: `validate_password_encoding()`
  - L81–84: `passwords_must_match()`
- L87–99: class `StaffMemberRead`
- L102–103: class `StaffPaginationMeta`
- L106–108: class `StaffListData`
- L111–112: class `StaffListResponse`
- L115–117: class `StaffMutationData`
- L120–121: class `StaffMutationResponse`
- L124–126: class `StaffInvitationData`
- L129–130: class `StaffInvitationResponse`
- L133–134: class `StaffInvitationAcceptedData`
- L137–138: class `StaffInvitationAcceptedResponse`

## `backend/app/security/__init__.py`

36 lines. Security primitives for credentials, tokens and authorization policy.


## `backend/app/security/email_outbox.py`

89 lines. Authenticated encryption for durable email payloads.

- L27–28: class `EmailPayloadError`
- L31–32: class `ExpiredEmailPayloadError`
- L35–49: `decode_encryption_key()`
- L52–56: `encrypt_payload()`
- L59–89: `decrypt_payload()`

## `backend/app/security/passwords.py`

183 lines. Password hashing, verification and legacy PHP hash migration.

- L32–33: class `PasswordPolicyError`
- L37–42: class `PasswordCheck`
- L45–50: class `PasswordHasherProtocol`
  - L46–46: `hash()`
  - L48–48: `verify()`
  - L50–50: `check_needs_rehash()`
- L53–57: `default_password_hasher()`
- L60–183: class `PasswordManager`
  - L63–70: `__init__()`
  - L73–91: `validate_new_password()`
  - L94–100: `_validate_login_input()`
  - L102–105: `hash_password()`
  - L107–115: `_hash_unchecked()`
  - L117–174: `verify_and_update()`
  - L176–183: `burn_verification_time()`

## `backend/app/security/permissions.py`

247 lines. Central role-to-permission policy for the first eShop Assistant release.

- L17–86: class `Permission`
- L203–205: `permissions_for_role()`
- L208–214: `role_has_permission()`
- L217–222: `ensure_role_has_permissions()`
- L225–230: `ensure_role_has_any_permission()`
- L233–247: `ensure_resource_owner()`

## `backend/app/security/tokens.py`

278 lines. Access JWT and opaque token primitives.

- L25–26: class `TokenError`
- L29–30: class `TokenConfigurationError`
- L33–34: class `InvalidAccessTokenError`
- L38–44: class `AccessTokenClaims`
- L48–52: class `IssuedAccessToken`
- L56–61: class `IssuedRefreshToken`
- L64–65: `_generate_opaque_token()`
- L68–78: `_hash_opaque_token()`
- L81–82: `hash_refresh_token()`
- L85–86: `generate_email_verification_token()`
- L89–90: `hash_email_verification_token()`
- L93–94: `generate_password_reset_token()`
- L97–98: `hash_password_reset_token()`
- L101–102: `generate_staff_invitation_token()`
- L105–106: `hash_staff_invitation_token()`
- L109–110: `generate_customer_email_change_token()`
- L113–114: `hash_customer_email_change_token()`
- L117–125: `verify_refresh_token()`
- L128–278: class `TokenService`
  - L131–146: `__init__()`
  - L149–150: `access_token_lifetime_seconds()`
  - L153–154: `refresh_token_lifetime()`
  - L156–199: `issue_access_token()`
  - L201–265: `decode_access_token()`
  - L267–278: `generate_refresh_token()`

## `backend/app/services/__init__.py`

1 lines. Application services and business use cases; import from the owning module.


## `backend/app/services/auth_audit.py`

183 lines. Privacy-conscious authentication event auditing helpers.

- L32–73: `classify_client()`
- L76–86: `mask_ip_address()`
- L89–139: `add_auth_audit_event()`
- L142–160: `persist_auth_audit_event()`
- L163–183: `public_auth_metadata()`

## `backend/app/services/authentication.py`

447 lines. Credential validation, login and refresh-token rotation use cases.

- L30–32: `_dummy_password_hash()`
- L36–39: class `CredentialResult`
- L42–103: class `AuthenticationService`
  - L45–54: `__init__()`
  - L56–103: `authenticate()`
- L110–116: class `LoginResult`
- L119–269: class `LoginService`
  - L122–133: `__init__()`
  - L135–152: `customer_login()`
  - L154–171: `staff_login()`
  - L173–269: `_login()`
- L276–279: class `RefreshResult`
- L282–447: class `RefreshService`
  - L285–287: `__init__()`
  - L289–447: `refresh()`

## `backend/app/services/authorization.py`

33 lines. Authoritative service-layer actor checks; callers own transaction and lock order.

- L11–18: `active_actor()`
- L21–25: `authorized_actor()`
- L28–33: `authorized_manager()`

## `backend/app/services/catalog.py`

117 lines. Read-oriented public catalog use cases.

- L18–20: class `CategoryWithCount`
- L24–27: class `CategoryDetail`
- L31–36: class `ProductPage`
- L39–117: class `CatalogService`
  - L42–49: `__init__()`
  - L51–55: `get_product_detail()`
  - L57–58: `get_product_availability()`
  - L60–61: `list_categories()`
  - L63–67: `list_categories_with_counts()`
  - L69–77: `get_category_detail()`
  - L79–117: `list_products()`

## `backend/app/services/catalog_admin.py`

351 lines. Category and product metadata administration; catalog writes retain the advisory lock.

- L30–34: `require_product()`
- L38–42: class `CategoryAdminPage`
- L45–199: class `CategoryAdministrationService`
  - L46–47: `__init__()`
  - L49–58: `_authorize()`
  - L61–68: `_snapshot()`
  - L71–88: `_validate_image_url()`
  - L90–95: `_get_category()`
  - L97–109: `_ancestors()`
  - L111–122: `_assert_no_active_descendants()`
  - L124–134: `list_categories()`
  - L136–138: `get_category()`
  - L140–162: `create_category()`
  - L164–199: `update_category()`
- L203–207: class `ProductAdminPage`
- L210–351: class `ProductAdministrationService`
  - L211–212: `__init__()`
  - L214–216: `_authorize()`
  - L219–225: `_audit_details()`
  - L227–248: `_validate_category()`
  - L251–255: `_validate_publishable()`
  - L257–268: `list_products()`
  - L270–272: `get_product()`
  - L274–293: `create_product()`
  - L295–325: `update_product()`
  - L327–351: `update_availability()`

## `backend/app/services/catalog_admin_media.py`

356 lines. Variant pricing and image administration; preserve parent-product locks and compensating media cleanup.

- L29–33: `authorize_media()`
- L36–184: class `VariantAdministrationService`
  - L37–38: `__init__()`
  - L40–44: `_variant()`
  - L47–61: `_validate_fields()`
  - L63–73: `_check_identifiers()`
  - L76–78: `_check_published_default()`
  - L81–84: `_safe_details()`
  - L86–97: `_make_default()`
  - L99–102: `list_variants()`
  - L104–108: `get_variant()`
  - L110–137: `create_variant()`
  - L139–184: `update_variant()`
- L189–356: class `ProductImageAdministrationService`
  - L190–192: `__init__()`
  - L194–198: `_image()`
  - L201–204: `_details()`
  - L206–213: `_promote()`
  - L215–218: `list_images()`
  - L220–223: `get_image()`
  - L225–263: `create_image()`
  - L265–304: `update_image()`
  - L306–337: `delete_image()`
  - L339–342: `read_admin_content()`
  - L344–348: `read_public_content()`
  - L350–356: `_read_key()`

## `backend/app/services/customer_addresses.py`

281 lines. Customer-owned saved address read and write use cases.

- L25–31: class `CustomerAddressPage`
- L34–281: class `CustomerAddressService`
  - L37–48: `__init__()`
  - L51–55: `_require_active_customer()`
  - L57–60: `_ensure_customer()`
  - L62–67: `_owned_address()`
  - L69–74: `_audit_change()`
  - L76–104: `list_own_addresses()`
  - L106–123: `get_own_address()`
  - L126–140: `check_draft_serviceability()`
  - L142–151: `check_saved_address_serviceability()`
  - L153–179: `create_own_address()`
  - L181–210: `update_own_address()`
  - L213–250: `delete_own_address()`
  - L252–281: `select_own_default_address()`

## `backend/app/services/customer_assistant.py`

783 lines. Grounded customer shopping assistant with an optional OpenAI-compatible generator.

- L87–92: class `ProviderCompletion`
- L96–100: class `KnowledgeContext`
- L103–107: class `AssistantTextProvider`
  - L104–107: `generate()`
- L110–187: class `OpenAICompatibleProvider`
  - L113–114: `__init__()`
  - L116–187: `generate()`
- L190–195: `_safe_token_count()`
- L198–214: `_intent_for()`
- L217–225: `_keywords()`
- L228–238: `_price_bounds()`
- L241–242: `_is_prompt_injection()`
- L245–252: `_redact_sensitive_text()`
- L255–264: `_contextualize_message()`
- L267–331: `_safe_provider_answer()`
- L348–351: `_customer_id()`
- L354–783: class `CustomerAssistantService`
  - L355–362: `__init__()`
  - L364–546: `reply()`
  - L548–563: `list_conversations()`
  - L565–584: `get_conversation()`
  - L586–593: `delete_conversation()`
  - L596–602: `_owned_conversation()`
  - L604–612: `_check_conversation()`
  - L614–691: `_find_products()`
  - L693–700: `_find_owned_order()`
  - L703–749: `_fallback_answer()`
  - L751–783: `_record_run()`

## `backend/app/services/customer_cart.py`

268 lines. MVP-01: authenticated-customer cart CRUD; carts do not hold or deduct stock.

- L24–268: class `CustomerCartService`
  - L25–26: `__init__()`
  - L29–31: `_customer_id()`
  - L33–37: `_validate_customer()`
  - L40–43: `_purchasable()`
  - L45–123: `_build_projection()`
  - L125–126: `_project()`
  - L128–133: `get_quote()`
  - L135–188: `get_delivery_quote()`
  - L190–193: `get_cart()`
  - L195–201: `_audit()`
  - L203–207: `_finish_write()`
  - L209–239: `set_item()`
  - L241–254: `delete_item()`
  - L256–268: `clear_cart()`

## `backend/app/services/customer_profile.py`

501 lines. Customer-owned profile and verified email-change use cases.

- L32–147: class `CustomerProfileService`
  - L35–41: `__init__()`
  - L43–56: `get_own_profile()`
  - L58–128: `update_own_profile()`
  - L131–147: `_normalize_phone()`
- L151–155: class `CustomerEmailChangeResult`
- L158–501: class `CustomerEmailChangeService`
  - L161–172: `__init__()`
  - L174–313: `request_email_change()`
  - L315–438: `verify_email_change()`
  - L440–456: `_record_ineligible_request()`
  - L458–476: `_persist_ineligible_audit()`
  - L478–481: `_ensure_delivery_available()`
  - L484–488: `_aware_now()`
  - L491–501: `_normalize_email()`

## `backend/app/services/delivery_serviceability.py`

204 lines. Exact delivery coverage, authoritative pricing and manager configuration.

- L18–23: `normalize_locality()`
- L26–31: `normalize_postal_code()`
- L35–40: class `ServiceabilityResult`
- L43–82: class `DeliveryServiceabilityResolver`
  - L53–54: `__init__()`
  - L56–82: `check()`
- L89–92: class `DeliveryZonePricing`
- L96–103: class `DeliveryPrice`
- L106–113: `_money()`
- L116–141: `calculate_delivery_price()`
- L144–204: class `DeliveryConfigurationService`
  - L145–146: `__init__()`
  - L148–149: `_actor()`
  - L152–161: `_snapshot()`
  - L163–165: `list_zones()`
  - L167–204: `update_zone()`

## `backend/app/services/email_delivery.py`

241 lines. SMTP/console transport and rendering for encrypted email-outbox messages.

- L18–19: class `EmailDeliveryError`
- L22–23: class `EmailDeliveryDisabledError`
- L26–241: class `EmailDeliveryService`
  - L29–30: `__init__()`
  - L33–37: `_build_link()`
  - L39–59: `_message()`
  - L61–78: `_send_smtp()`
  - L80–105: `_deliver()`
  - L107–181: `_render_outbox_payload()`
  - L183–197: `deliver_outbox_payload()`
  - L199–211: `send_test_message()`
  - L215–220: `send_verification_email()`
  - L222–227: `send_staff_invitation_email()`
  - L229–234: `send_password_reset_email()`
  - L236–241: `send_password_changed_notice()`

## `backend/app/services/email_outbox.py`

73 lines. Create encrypted outbox rows inside the caller's business transaction.

- L14–73: class `EmailOutboxService`
  - L17–19: `__init__()`
  - L21–73: `enqueue()`

## `backend/app/services/errors.py`

213 lines. Safe application errors raised by service-layer use cases.

- L15–21: class `ResourceNotFoundError`
  - L16–21: `__init__()`
- L24–26: class `BusinessConflictError`
  - L25–26: `__init__()`
- L29–35: class `InvalidPaginationError`
  - L30–35: `__init__()`
- L38–44: class `InvalidCatalogFilterError`
  - L39–44: `__init__()`
- L47–55: class `AuthenticationFailedError`
  - L50–55: `__init__()`
- L58–66: class `AuthenticationRequiredError`
  - L61–66: `__init__()`
- L69–77: class `OriginNotAllowedError`
  - L72–77: `__init__()`
- L80–88: class `InvalidRefreshTokenError`
  - L83–88: `__init__()`
- L91–99: class `PermissionDeniedError`
  - L94–99: `__init__()`
- L102–110: class `InvalidEmailVerificationTokenError`
  - L105–110: `__init__()`
- L113–121: class `EmailNotVerifiedError`
  - L116–121: `__init__()`
- L124–132: class `InvalidPasswordResetTokenError`
  - L127–132: `__init__()`
- L135–143: class `StaffInvitationDeliveryUnavailableError`
  - L138–143: `__init__()`
- L146–154: class `InvalidStaffInvitationError`
  - L149–154: `__init__()`
- L157–168: class `RateLimitExceededError`
  - L160–168: `__init__()`
- L171–179: class `InvalidCustomerEmailChangeTokenError`
  - L174–179: `__init__()`
- L182–190: class `CustomerEmailChangeDeliveryUnavailableError`
  - L185–190: `__init__()`
- L194–203: `transaction_write()`
- L207–213: `rollback_on_error()`

## `backend/app/services/inventory_common.py`

77 lines. Shared inventory validation, durable replay and stock-write staging.

- L20–26: `validate_idempotency_key()`
- L29–34: `check_quantity_unit()`
- L39–41: `inventory_digest()`
- L44–54: `replay_stock()`
- L57–77: `stage_stock_write()`

## `backend/app/services/inventory_reporting.py`

96 lines. Permission-checked, read-only inventory reporting and discrepancy detection.

- L14–96: class `InventoryReportingService`
  - L15–17: `__init__()`
  - L19–20: `_authorize()`
  - L22–24: `_require_variant()`
  - L26–35: `availability()`
  - L37–42: `batches()`
  - L44–49: `batch()`
  - L51–63: `movements()`
  - L65–71: `alerts()`
  - L73–96: `reconciliation()`

## `backend/app/services/inventory_reservations.py`

295 lines. Internal order-item reservations and FEFO allocation primitives (Phase 9.4).

- L24–27: class `ReservationOutcome`
- L31–36: class `ConsumptionOutcome`
- L39–295: class `InventoryReservationService`
  - L47–50: `__init__()`
  - L52–69: `_item_context()`
  - L71–79: `_lock_batches()`
  - L81–85: `_held()`
  - L87–90: `_check_sellable()`
  - L92–99: `_audit()`
  - L101–160: `reserve()`
  - L162–171: `_load_for_transition()`
  - L173–218: `consume_order_item()`
  - L220–221: `release_order_item()`
  - L223–225: `expire_order_item()`
  - L227–242: `_close_hold_group()`
  - L245–248: `_mark_closed()`
  - L250–259: `close()`
  - L261–295: `expire_due()`

## `backend/app/services/inventory_writes.py`

236 lines. Inventory receipts, adjustments and batch status writes; preserve lock order, ledger and idempotency.

- L33–34: `request_digest()`
- L47–51: `adjustment_digest()`
- L54–236: class `InventoryWriteService`
  - L55–56: `__init__()`
  - L58–69: `_batch_with_variant()`
  - L71–75: `_reserved()`
  - L77–139: `adjust()`
  - L141–183: `change_status()`
  - L185–236: `receive()`

## `backend/app/services/media_storage.py`

134 lines. Validated image ingest and private, local, non-web-root object storage.

- L29–32: class `ValidatedImage`
- L35–72: `validate_image()`
- L75–134: class `LocalMediaStore`
  - L76–77: `__init__()`
  - L80–81: `is_managed_key()`
  - L83–86: `_path()`
  - L88–106: `save()`
  - L108–119: `read()`
  - L121–125: `delete()`
  - L127–134: `list_managed_files()`

## `backend/app/services/order_management.py`

595 lines. Order lifecycle, customer cancellation and atomic COD checkout.

- L47–50: class `OrderMutationResult`
- L54–56: class `PendingOrderExpiryResult`
- L59–369: class `OrderManagementService`
  - L62–64: `__init__()`
  - L66–67: `_actor()`
  - L69–75: `_history()`
  - L77–83: `_audit()`
  - L85–92: `list_manager_orders()`
  - L94–100: `list_delivery_queue()`
  - L102–113: `transition_delivery_order()`
  - L115–120: `get_manager_order()`
  - L122–126: `_order_reservation_rows()`
  - L128–141: `_release_pending_reservations()`
  - L143–151: `_record_cancellation()`
  - L153–165: `_cancel_locked_order()`
  - L167–184: `cancel_customer_order()`
  - L186–201: `cancel_manager_order()`
  - L203–217: `_expire_order_holds()`
  - L219–243: `_confirmation_expired()`
  - L245–319: `transition_manager_order()`
  - L322–326: `_worker_can_expire()`
  - L328–369: `expire_due_pending_orders()`
- L372–403: class `CustomerOrderService`
  - L373–374: `__init__()`
  - L376–385: `get_order()`
  - L387–398: `list_orders()`
  - L401–403: `count_orders()`
- L411–415: `_money()`
- L418–595: class `CODCheckoutService`
  - L419–423: `__init__()`
  - L426–428: `_hash()`
  - L431–445: `_response()`
  - L447–595: `place_order()`

## `backend/app/services/rate_limiting.py`

170 lines. Shared PostgreSQL fixed-window rate limiting with HMAC-only subjects.

- L25–39: class `RateLimitRule`
  - L33–39: `__post_init__()`
- L43–52: class `RateLimitOutcome`
  - L51–52: `allowed()`
- L55–170: class `RateLimitService`
  - L64–66: `__init__()`
  - L68–71: `digest_subject()`
  - L73–113: `enforce()`
  - L115–170: `_consume()`

## `backend/app/services/registration.py`

439 lines. Customer registration, verification and password-recovery use cases.

- L22–27: class `RegistrationResult`
- L30–249: class `CustomerRegistrationService`
  - L33–44: `__init__()`
  - L47–48: `normalize_email()`
  - L51–52: `_can_verify()`
  - L54–67: `_issue_token()`
  - L69–82: `_stage_verification()`
  - L84–168: `register()`
  - L170–188: `resend_verification()`
  - L190–249: `verify_email()`
- L253–257: class `PasswordResetRequestResult`
- L261–265: class `PasswordResetCompleted`
- L268–439: class `PasswordRecoveryService`
  - L271–282: `__init__()`
  - L285–286: `normalize_email()`
  - L288–340: `request_reset()`
  - L342–439: `reset_password()`

## `backend/app/services/sessions.py`

323 lines. Persisted access-session validation, history and revocation use cases.

- L24–29: class `AuthenticatedPrincipal`
- L33–36: class `SessionRevocationResult`
- L40–46: class `SessionHistoryPage`
- L49–323: class `SessionService`
  - L52–54: `__init__()`
  - L56–112: `authenticate_access_token()`
  - L114–136: `list_sessions()`
  - L138–171: `revoke_session()`
  - L173–205: `revoke_other_sessions()`
  - L207–261: `logout_by_refresh_token()`
  - L263–303: `logout_all_sessions()`
  - L305–323: `_revoke_session()`

## `backend/app/services/staff_administration.py`

531 lines. Super Admin staff provisioning and lifecycle operations.

- L33–37: class `StaffPage`
- L41–43: class `StaffOperationResult`
- L46–530: class `StaffAdministrationService`
  - L54–65: `__init__()`
  - L68–69: `_normalize_email()`
  - L72–73: `_normalize_username()`
  - L75–86: `_authorize_actor()`
  - L89–91: `_require_staff_role()`
  - L93–113: `_audit()`
  - L115–128: `_issue_invitation()`
  - L130–152: `list_staff()`
  - L154–247: `create_staff()`
  - L249–295: `update_staff_role()`
  - L297–387: `set_staff_active()`
  - L389–430: `resend_invitation()`
  - L432–530: `accept_invitation()`

## `backend/app/services/super_admin_bootstrap.py`

105 lines. Explicit, one-time bootstrap for the first Super Admin on a new database.

- L18–105: class `SuperAdminBootstrapService`
  - L21–23: `__init__()`
  - L25–105: `bootstrap()`

## `backend/app/workers/__init__.py`

1 lines. Background workers for durable application tasks.


## `backend/app/workers/email_outbox.py`

192 lines. Concurrent-safe at-least-once delivery worker for the encrypted email outbox.

- L29–34: class `BatchResult`
- L37–192: class `EmailOutboxWorker`
  - L40–54: `__init__()`
  - L56–71: `_claim()`
  - L74–90: `_error_code()`
  - L92–105: `_acknowledge_sent()`
  - L107–126: `_record_failure()`
  - L128–175: `process_batch()`
  - L177–192: `run_forever()`

## `backend/app/workers/email_outbox_cli.py`

50 lines. Command-line entry point for the durable email-outbox worker.

- L13–46: `main()`

## `backend/app/workers/inventory_reservation_expiry_cli.py`

42 lines. Expire stale pending COD orders and their FEFO holds in one transaction.

- L17–38: `main()`

## `backend/app/workers/media_cleanup.py`

51 lines. Operator-triggered orphan reconciliation for local product-image objects.

- L19–30: `reconcile()`
- L33–47: `main()`

## `web/src/app/(customer)/addresses/loading.tsx`

9 lines. 

- L1: `Loading`

## `web/src/app/(customer)/addresses/page.tsx`

3 lines. 

- L3: `Page`
- App Router page entry point.

## `web/src/app/(customer)/assistant/page.tsx`

3 lines. 

- L3: `Page`
- App Router page entry point.

## `web/src/app/(customer)/cart/page.tsx`

3 lines. 

- L3: `Page`
- App Router page entry point.

## `web/src/app/(customer)/checkout/page.tsx`

3 lines. 

- L3: `Page`
- App Router page entry point.

## `web/src/app/(customer)/error.tsx`

2 lines. 


## `web/src/app/(customer)/layout.tsx`

6 lines. 

- L4: `CustomerLayout`

## `web/src/app/(customer)/loading.tsx`

1 lines. 


## `web/src/app/(customer)/login/page.tsx`

4 lines. 

- L4: `Page`
- App Router page entry point.

## `web/src/app/(customer)/not-found.tsx`

1 lines. 


## `web/src/app/(customer)/orders/[id]/loading.tsx`

2 lines. 

- L2: `Loading`

## `web/src/app/(customer)/orders/[id]/page.tsx`

11 lines. 

- L5: `Page`
- App Router page entry point.

## `web/src/app/(customer)/orders/loading.tsx`

2 lines. 

- L2: `Loading`

## `web/src/app/(customer)/orders/page.tsx`

3 lines. 

- L3: `Page`
- App Router page entry point.

## `web/src/app/(customer)/page.tsx`

54 lines. 

- L8: `dynamic`
- L10: `Home`
- App Router page entry point.

## `web/src/app/(customer)/products/[slug]/loading.tsx`

6 lines. 

- L1: `ProductDetailLoading`

## `web/src/app/(customer)/products/[slug]/not-found.tsx`

2 lines. 

- L2: `ProductNotFound`

## `web/src/app/(customer)/products/[slug]/page.tsx`

28 lines. 

- L7: `dynamic`
- L8: `ProductDetail`
- App Router page entry point.

## `web/src/app/(customer)/products/loading.tsx`

8 lines. 

- L1: `ProductsLoading`

## `web/src/app/(customer)/products/page.tsx`

70 lines. 

- L9: `Params`
- L10: `sortLabels`
- L14: `dynamic`
- L16: `Products`
- App Router page entry point.

## `web/src/app/(customer)/register/page.tsx`

4 lines. 

- L4: `Page`
- App Router page entry point.

## `web/src/app/(customer)/verify-email/page.tsx`

4 lines. 

- L4: `Page`
- App Router page entry point.

## `web/src/app/global-error.tsx`

5 lines. 

- L3: `GlobalError`

## `web/src/app/layout.tsx`

22 lines. 

- L11: `metadata`
- L16: `RootLayout`

## `web/src/app/manager/(workspace)/categories/page.tsx`

2 lines. 

- L2: `CategoriesPage`
- App Router page entry point.

## `web/src/app/manager/(workspace)/delivery/page.tsx`

2 lines. 

- L2: `Page`
- App Router page entry point.

## `web/src/app/manager/(workspace)/error.tsx`

2 lines. 


## `web/src/app/manager/(workspace)/inventory/page.tsx`

8 lines. 

- L2: `dynamic`
- L3: `InventoryPage`
- App Router page entry point.

## `web/src/app/manager/(workspace)/layout.tsx`

6 lines. 

- L4: `ManagerWorkspaceLayout`

## `web/src/app/manager/(workspace)/loading.tsx`

1 lines. 


## `web/src/app/manager/(workspace)/not-found.tsx`

1 lines. 


## `web/src/app/manager/(workspace)/orders/[id]/page.tsx`

8 lines. 

- L3: `dynamic`
- L4: `Page`
- App Router page entry point.

## `web/src/app/manager/(workspace)/orders/page.tsx`

8 lines. 

- L2: `dynamic`
- L3: `Page`
- App Router page entry point.

## `web/src/app/manager/(workspace)/page.tsx`

2 lines. 

- L2: `ManagerHome`
- App Router page entry point.

## `web/src/app/manager/(workspace)/products/[id]/page.tsx`

2 lines. 

- L2: `ProductDetailPage`
- App Router page entry point.

## `web/src/app/manager/(workspace)/products/page.tsx`

2 lines. 

- L2: `ProductsPage`
- App Router page entry point.

## `web/src/app/manager/layout.tsx`

3 lines. 

- L3: `ManagerLayout`

## `web/src/app/manager/login/page.tsx`

4 lines. 

- L4: `ManagerLogin`
- App Router page entry point.

## `web/src/app/not-found.tsx`

3 lines. 

- L3: `NotFound`

## `web/src/components/catalog/add-to-cart.tsx`

51 lines. 

- L13: `AddToCart`

## `web/src/components/catalog/catalog-toolbar.tsx`

99 lines. 

- L7: `sortOptions`
- L16: `CatalogToolbar`

## `web/src/components/catalog/product-detail-interactive.tsx`

161 lines. 

- L13: `amountLabel`
- L18: `ProductDetailInteractive`

## `web/src/components/catalog/product-tile.tsx`

20 lines. 

- L7: `ProductTile`

## `web/src/components/customer/address-editor-fields.tsx`

68 lines. 

- L4: `contactFields`
- L8: `locationFields`
- L15: `AddressForm`
- L16: `emptyForm`
- L17: `formFrom`
- L20: `payloadFrom`
- L26: `Coverage`
- L35: `AddressEditorFields`

## `web/src/components/customer/addresses-panel.tsx`

178 lines. 

- L13: `ConfirmAction`
- L14: `errorText`
- L15: `addressLines`
- L17: `AddressesPanel`

## `web/src/components/customer/assistant-composer.tsx`

11 lines. 

- L3: `AssistantComposer`

## `web/src/components/customer/assistant-history.tsx`

35 lines. 

- L5: `Props`
- L6: `AssistantHistory`
- L22: `AssistantHistoryDrawer`

## `web/src/components/customer/assistant-panel.tsx`

268 lines. 

- L15: `View`
- L16: `OwnedDetail`
- L17: `RecentReply`
- L18: `PendingMessage`
- L19: `Uncertain`
- L20: `PAGE_SIZE`
- L21: `errorMessage`
- L32: `statusCopy`
- L38: `LatestDetails`
- L73: `MessageBubble`
- L80: `AssistantPanel`

## `web/src/components/customer/cart-panel.tsx`

234 lines. 

- L13: `CartConfirmAction`
- L15: `failureMessage`
- L19: `availabilityClass`
- L24: `QuantityEditor`
- L45: `CartPanel`

## `web/src/components/customer/checkout-address-editor.tsx`

28 lines. 

- L7: `CheckoutAddressEditor`

## `web/src/components/customer/checkout-panel.tsx`

322 lines. 

- L13: `message`
- L14: `storage`
- L15: `when`
- L17: `CheckoutReceipt`
- L50: `CheckoutPanel`

## `web/src/components/customer/customer-account-layout.tsx`

10 lines. 

- L4: `CustomerAccountLayout`

## `web/src/components/customer/customer-account-nav.tsx`

22 lines. 

- L6: `links`
- L13: `CustomerAccountNav`

## `web/src/components/customer/customer-chrome.tsx`

18 lines. 

- L7: `authPaths`
- L8: `CustomerChrome`

## `web/src/components/customer/customer-footer.tsx`

16 lines. 

- L6: `CustomerFooter`

## `web/src/components/customer/customer-guard.tsx`

28 lines. 

- L10: `CustomerGuard`

## `web/src/components/customer/customer-header.tsx`

107 lines. 

- L9: `guestLinks`
- L10: `customerLinks`
- L12: `CustomerHeader`

## `web/src/components/customer/login-form.tsx`

47 lines. 

- L14: `LoginForm`

## `web/src/components/customer/order-detail-panel.tsx`

115 lines. 

- L15: `missing`
- L16: `message`
- L18: `OrderDetailPanel`

## `web/src/components/customer/order-presentation.tsx`

15 lines. 

- L7: `OrderStatusBadge`
- L8: `PaymentStatusBadge`
- L9: `OrderSkeleton`
- L10: `OrderTimeline`
- L13: `OrderItems`
- L14: `OrderReceipt`
- L15: `OrderDeliveryAddress`

## `web/src/components/customer/orders-panel.tsx`

51 lines. 

- L18: `safePage`
- L23: `message`
- L25: `OrdersPanel`

## `web/src/components/customer/register-form.tsx`

52 lines. 

- L13: `RegisterForm`

## `web/src/components/customer/storefront-icons.tsx`

19 lines. 

- L3: `StorefrontIconName`
- L4: `paths`
- L17: `StorefrontIcon`

## `web/src/components/customer/verification-form.tsx`

49 lines. 

- L12: `VerificationForm`

## `web/src/components/manager/category-admin.tsx`

134 lines. 

- L19: `emptyCategory`
- L20: `Filters`
- L21: `defaultFilters`
- L23: `CategoryAdmin`
- L27: `CategoryAdminWorkspace`

## `web/src/components/manager/category-picker.tsx`

51 lines. 

- L7: `CategoryPicker`

## `web/src/components/manager/inventory-panel.tsx`

341 lines. 

- L25: `View`
- L26: `Action`
- L27: `views`
- L34: `blankReceipt`
- L35: `blankAdjustment`
- L36: `blankStatus`
- L37: `readable`
- L38: `nice`
- L39: `badgeTone`
- L45: `stockStore`
- L46: `Panel`
- L49: `ReportState`
- L55: `InventoryReport`
- L64: `StockDialogActions`
- L70: `movementColumns`
- L78: `reconColumns`
- L87: `InventoryPanel`

## `web/src/components/manager/inventory-variant-picker.tsx`

45 lines. 

- L11: `InventoryVariantPicker`

## `web/src/components/manager/manager-dashboard.tsx`

131 lines. 

- L13: `MetricState`
- L14: `RecentOrder`
- L15: `StockAlert`
- L16: `PanelState`
- L17: `emptyPanel`
- L18: `icons`
- L19: `compactNumber`
- L21: `ManagerDashboard`

## `web/src/components/manager/manager-delivery-panel.tsx`

186 lines. 

- L15: `ZoneEditor`
- L16: `DeliveryTab`
- L17: `toEditor`
- L18: `destination`
- L20: `ManagerDeliveryPanel`

## `web/src/components/manager/manager-icons.tsx`

31 lines. 

- L3: `ManagerIconName`
- L6: `ManagerIcon`

## `web/src/components/manager/manager-login-form.tsx`

41 lines. 

- L11: `ManagerLoginForm`

## `web/src/components/manager/manager-order-detail.tsx`

169 lines. 

- L16: `PendingAction`
- L17: `itemColumns`
- L23: `ManagerOrderDetailPanel`

## `web/src/components/manager/manager-orders-panel.tsx`

73 lines. 

- L17: `ManagerOrdersPanel`

## `web/src/components/manager/manager-shell.tsx`

118 lines. 

- L10: `SIDEBAR_PREF`
- L11: `ManagerShell`

## `web/src/components/manager/product-admin.tsx`

80 lines. 

- L22: `blank`
- L23: `Filters`
- L24: `defaults`
- L26: `ProductAdmin`
- L30: `ProductAdminWorkspace`

## `web/src/components/manager/product-details.tsx`

92 lines. 

- L20: `ProductTab`
- L21: `formFrom`
- L25: `ProductDetails`
- L29: `ProductWorkspace`

## `web/src/components/manager/product-fields.tsx`

39 lines. 

- L7: `ProductFields`

## `web/src/components/manager/product-images.tsx`

108 lines. 

- L19: `AdminPreview`
- L32: `blank`
- L33: `ImageFields`
- L39: `ProductImages`

## `web/src/components/manager/product-variants.tsx`

84 lines. 

- L19: `empty`
- L20: `fromRecord`
- L24: `VariantFields`
- L47: `ProductVariants`

## `web/src/components/shared/admin-table.tsx`

36 lines. 

- L5: `TableVariant`
- L6: `DataColumn`
- L7: `DataTable`
- L17: `TableFilterBar`
- L20: `TablePager`
- L29: `StatusBadge`
- L32: `TableMessage`

## `web/src/components/shared/auth-frame.tsx`

65 lines. 

- L4: `AuthFrameProps`
- L13: `copy`
- L30: `AuthFrame`

## `web/src/components/shared/auth-loading.tsx`

14 lines. 

- L3: `AuthLoading`

## `web/src/components/shared/cards.tsx`

34 lines. 

- L7: `CardImage`
- L10: `CategoryCard`
- L17: `ProductCard`

## `web/src/components/shared/focused-dialog.tsx`

55 lines. 

- L7: `useDialogFocus`
- L42: `FocusedDialog`
- L53: `ConfirmationDialog`

## `web/src/components/shared/forms.tsx`

19 lines. 

- L3: `FieldMeta`
- L4: `AriaField`
- L5: `fieldAria`
- L8: `FieldFrame`
- L11: `FormField`
- L14: `SelectField`
- L17: `TextareaField`

## `web/src/components/shared/pagination.tsx`

11 lines. 

- L4: `Pagination`

## `web/src/components/shared/password-field.tsx`

12 lines. 

- L5: `PasswordFieldProps`
- L6: `PasswordField`

## `web/src/components/shared/safe-product-image.tsx`

10 lines. 

- L4: `SafeProductImage`

## `web/src/components/shared/states.tsx`

30 lines. 

- L5: `PageContainer`
- L8: `SurfaceCard`
- L11: `Notice`
- L14: `LoadingState`
- L17: `EmptyState`
- L20: `ErrorState`
- L24: `SectionError`
- L28: `SectionLoading`
- L30: `SectionNotFound`

## `web/src/components/shared/table-button.tsx`

6 lines. 

- L2: `Props`
- L4: `TableButton`

## `web/src/lib/assistant/assistant-client.ts`

171 lines. 

- L2: `AssistantMode`
- L3: `AssistantProviderStatus`
- L4: `AssistantIntent`
- L5: `AssistantVariant`
- L6: `AssistantProduct`
- L7: `AssistantOrder`
- L8: `AssistantSource`
- L9: `AssistantReply`
- L10: `ConversationSummary`
- L11: `ConversationMessage`
- L12: `ConversationList`
- L13: `ConversationDetail`
- L14: `AssistantClientContract`
- L23: `AssistantContractError`
- L26: `fail`
- L27: `money`
- L28: `currency`
- L29: `maybeQuota`
- L30: `modes`
- L31: `providers`
- L32: `intents`
- L33: `sourceTypes`
- L34: `id`
- L35: `maxList`
- L36: `normalizeAssistantMessage`
- L42: `conversationIdFromQuery`
- L48: `summary`
- L53: `checkedConversationList`
- L60: `checkedConversationDetail`
- L75: `checkedVariant`
- L81: `checkedProduct`
- L88: `checkedOrder`
- L94: `checkedAssistantReply`
- L112: `isGroundedFallback`
- L113: `orderSourceId`
- L119: `formatAssistantDate`
- L120: `createAssistantClient`
- L150: `assistantPrompts`
- L156: `isUncertainAssistantMutation`
- L161: `confirmedReplyMessage`

## `web/src/lib/auth/auth-provider.tsx`

22 lines. 

- L6: `CustomerAuth`
- L7: `AuthContext`
- L8: `CustomerAuthProvider`
- L18: `useCustomerAuth`

## `web/src/lib/auth/customer-session.ts`

104 lines. 

- L5: `CustomerIdentity`
- L6: `CustomerAuthStatus`
- L7: `CustomerSnapshot`
- L8: `CustomerSession`
- L20: `isCustomer`
- L23: `assertCustomer`
- L29: `createCustomerSession`

## `web/src/lib/auth/purchase-intent.ts`

27 lines. 

- L1: `PurchaseIntent`
- L2: `Store`
- L4: `KEY`
- L5: `TTL`
- L6: `validatePurchaseIntent`
- L12: `savePurchaseIntent`
- L17: `readPurchaseIntent`
- L20: `takePurchaseIntent`
- L24: `authJourneyHref`

## `web/src/lib/auth/safe-return.ts`

19 lines. 

- L4: `ROUTES`
- L5: `safeCustomerReturnTo`
- L16: `customerLoginHref`

## `web/src/lib/auth/session-transport.ts`

79 lines. 

- L3: `RequestOptions`
- L4: `StaffRequestOptions`
- L5: `RawOptions`
- L6: `ApiError`
- L12: `isIdentity`
- L16: `responseError`
- L30: `createTransport`
- L54: `SessionAccess`
- L56: `createAuthenticatedRequest`

## `web/src/lib/cart/cart-client.ts`

144 lines. 

- L3: `CartAvailability`
- L4: `CartBlockerCode`
- L5: `CartLine`
- L6: `CartRead`
- L7: `CartBlocker`
- L8: `CartQuote`
- L9: `CartRequest`
- L14: `CartContractError`
- L19: `fail`
- L20: `decimal`
- L21: `money`
- L22: `availability`
- L23: `blockerCodes`
- L26: `normalizeCartQuantity`
- L36: `checkedItem`
- L44: `checkedCart`
- L58: `checkedQuote`
- L73: `cartAvailabilityLabel`
- L82: `formatCartQuantity`
- L87: `CART_CHANGED_EVENT`
- L88: `confirmedMutation`
- L94: `createCartClient`
- L123: `queueCartMutation`
- L132: `fractionalUnits`
- L133: `quantityRule`
- L137: `validateQuantityDraft`

## `web/src/lib/catalog/catalog-client.ts`

176 lines. 

- L1: `CatalogCategory`
- L5: `CatalogVariant`
- L11: `CatalogImage`
- L12: `CatalogProduct`
- L19: `CatalogPagination`
- L20: `CatalogFilter`
- L21: `CatalogClientContract`
- L29: `CatalogError`
- L38: `decimal`
- L40: `contract`
- L42: `catalogQuery`
- L55: `chooseVariant`
- L60: `quantityStep`
- L63: `isOrderableVariant`
- L66: `validPurchaseQuantity`
- L71: `formatCompareAt`
- L75: `primaryMedia`
- L80: `formatPrice`
- L85: `formatStock`
- L93: `nextCartQuantity`
- L105: `checkedCategoryReference`
- L108: `checkedCategory`
- L113: `checkedVariant`
- L122: `checkedProduct`
- L135: `createCatalogClient`

## `web/src/lib/catalog/catalog-server.ts`

4 lines. 

- L4: `catalog`

## `web/src/lib/checkout/checkout-client.ts`

248 lines. 

- L3: `Address`
- L4: `AddressDraft`
- L5: `Serviceability`
- L6: `DeliveryQuote`
- L7: `Receipt`
- L8: `RecentOrder`
- L9: `checkedAddressPageContract`
- L10: `checkedOrderPageContract`
- L11: `checkedDraftLocationContract`
- L12: `CheckoutClientContract`
- L21: `CheckoutContractError`
- L26: `fail`
- L27: `parseableDate`
- L28: `money`
- L29: `id`
- L30: `blocker`
- L32: `zone`
- L33: `checkedAddress`
- L41: `checkedAddressPage`
- L47: `checkedAddressDetail`
- L49: `checkedServiceability`
- L57: `checkedDeliveryQuote`
- L71: `checkedReceipt`
- L85: `checkedOrderPage`
- L95: `optionalFields`
- L96: `requiredFields`
- L97: `limits`
- L98: `checkedAddressInput`
- L125: `checkedDraftLocation`
- L130: `checkedNote`
- L135: `createCheckoutClient`
- L170: `quoteSignature`
- L181: `quotePresentation`
- L190: `QuoteState`
- L191: `emptyQuote`
- L192: `beginQuote`
- L195: `finishQuote`
- L198: `quoteAlignedFor`
- L201: `checkoutQuoteMatches`
- L206: `CheckoutAttempt`
- L207: `CorruptCheckoutAttempt`
- L208: `AttemptStore`
- L211: `PREFIX`
- L212: `freshCheckoutKey`
- L220: `checkedAttempt`
- L229: `newAttempt`
- L232: `storageKey`
- L233: `readPendingAttempt`
- L239: `writePendingAttempt`
- L242: `clearPendingAttempt`
- L245: `clearCompletedAttempt`

## `web/src/lib/manager/catalog-admin-client.ts`

249 lines. 

- L3: `CatalogStatus`
- L4: `CategorySort`
- L5: `ProductSort`
- L6: `CatalogFilters`
- L7: `CategoryForm`
- L8: `ProductForm`
- L9: `AdminCategory`
- L10: `AdminVariant`
- L11: `AdminImage`
- L12: `AdminProduct`
- L13: `AdminPagination`
- L14: `AdminList`
- L15: `AdminSession`
- L16: `CatalogAdminClient`
- L25: `CATALOG_PERMISSIONS`
- L29: `SLUG`
- L30: `CATEGORY_SORT`
- L31: `PRODUCT_SORT`
- L32: `FILTER_STATUS`
- L33: `PRODUCT_FILTERS`
- L35: `CatalogAdminError`
- L36: `positiveCatalogId`
- L41: `boundedPage`
- L42: `catalogAdminQuery`
- L66: `requiredName`
- L67: `optionalText`
- L68: `optionalId`
- L69: `slug`
- L70: `categoryImage`
- L75: `categoryPayload`
- L83: `productPayload`
- L92: `itemError`
- L93: `baseItem`
- L96: `categoryRecord`
- L103: `safeCatalogProduct`
- L121: `resultItem`
- L126: `resultList`
- L130: `catalogErrorMessage`
- L134: `createCatalogAdminClient`
- L154: `VariantForm`
- L155: `VariantRecord`
- L156: `ImageMetadata`
- L157: `ImageRecord`
- L158: `CatalogMediaClientContract`
- L166: `MEDIA_PERMISSIONS`
- L167: `VARIANT_UNITS`
- L168: `PACKAGE_UNITS`
- L169: `MAX_IMAGE_BYTES`
- L170: `MIME_TYPES`
- L171: `DECIMAL`
- L172: `numberText`
- L181: `textField`
- L186: `wholeNumber`
- L187: `flag`
- L188: `variantPayload`
- L203: `imageMetadata`
- L204: `imageUploadForm`
- L212: `safeAdminVariant`
- L223: `safeAdminImage`
- L229: `createCatalogMediaClient`

## `web/src/lib/manager/inventory-client.ts`

198 lines. 

- L2: `InventoryPage`
- L3: `InventoryBatch`
- L4: `InventoryAvailability`
- L5: `InventoryMovement`
- L6: `InventoryAlert`
- L7: `InventoryReconciliation`
- L8: `StockReceiptForm`
- L9: `StockAdjustmentForm`
- L10: `BatchStatusForm`
- L11: `StockAttempt`
- L12: `PendingStock`
- L13: `StockStore`
- L14: `InventoryClientContract`
- L25: `INVENTORY_PERMISSIONS`
- L29: `BATCH_STATUSES`
- L30: `ADJUSTMENT_TYPES`
- L31: `ALERT_TYPES`
- L32: `MOVEMENT_TYPES`
- L34: `InventoryError`
- L35: `decimalPattern`
- L36: `datePattern`
- L37: `has`
- L38: `inventoryId`
- L42: `optionalInventoryId`
- L43: `stockDecimal`
- L51: `isoDate`
- L56: `optionalDate`
- L57: `note`
- L62: `receiptPayload`
- L71: `adjustmentPayload`
- L75: `batchStatusPayload`
- L79: `pageNumber`
- L80: `inventoryQuery`
- L104: `invalid`
- L105: `quantity`
- L108: `dateOrNull`
- L109: `optionalId`
- L110: `batchRecord`
- L116: `movementRecord`
- L122: `availabilityRecord`
- L126: `alertRecord`
- L130: `reconciliationRecord`
- L135: `envelope`
- L136: `pageEnvelope`
- L140: `stockResult`
- L144: `statusResult`
- L145: `matching`
- L146: `createInventoryClient`
- L165: `PREFIX`
- L166: `freshInventoryKey`
- L174: `storeKey`
- L175: `validatedStockAttempt`
- L183: `newStockAttempt`
- L187: `readPendingStock`
- L194: `writePendingStock`
- L197: `clearPendingStock`
- L198: `inventoryErrorMessage`

## `web/src/lib/manager/manager-auth-provider.tsx`

17 lines. 

- L5: `Context`
- L6: `ManagerContext`
- L7: `ManagerAuthProvider`
- L17: `useManagerAuth`

## `web/src/lib/manager/manager-session.ts`

102 lines. 

- L4: `ManagerStatus`
- L5: `ManagerSnapshot`
- L6: `ManagerSession`
- L16: `isStaff`
- L19: `assertStaff`
- L24: `createManagerSession`

## `web/src/lib/manager/order-delivery-client.ts`

201 lines. 

- L2: `ManagerOrderSummary`
- L3: `ManagerOrderDetail`
- L4: `AdminPage`
- L5: `Zone`
- L6: `ZoneChanges`
- L7: `DeliveryItem`
- L8: `StatusOptions`
- L9: `ManagerSession`
- L10: `orderStatusPayloadContract`
- L11: `cancelOrderPayloadContract`
- L12: `ManagerOrdersClientContract`
- L18: `DeliveryClientContract`
- L29: `ManagerOrderError`
- L30: `ORDER_PERMISSIONS`
- L31: `ORDER_STATUSES`
- L32: `NEXT`
- L34: `money`
- L35: `failed`
- L36: `managerOrderId`
- L37: `managerPage`
- L38: `pageResult`
- L43: `managerOrdersQuery`
- L51: `checkedManagerOrderPage`
- L56: `checkedManagerOrderDetail`
- L61: `nextOrderStatus`
- L62: `orderStatusPayload`
- L72: `cancelOrderPayload`
- L78: `ZONE_KEYS`
- L79: `zoneMoney`
- L84: `zonePricingPayload`
- L98: `checkedZone`
- L105: `checkedZones`
- L110: `checkedZoneUpdate`
- L115: `checkedDeliveryQueue`
- L127: `managerErrorMessage`
- L128: `authenticatedClient`
- L133: `createManagerOrdersClient`
- L155: `createDeliveryClient`
- L174: `deliveryQueueSummary`
- L179: `deliveryNextStep`
- L184: `preparedDeliveryAction`
- L192: `deliveryZoneChanges`

## `web/src/lib/manager/payment-presentation.ts`

17 lines. 

- L2: `BadgeTone`
- L4: `PAYMENT_TONES`
- L9: `PAYMENT_LABELS`
- L15: `paymentStatusTone`
- L16: `paymentStatusLabel`
- L17: `paymentMethodLabel`

## `web/src/lib/manager/workspace-access.ts`

109 lines. 

- L3: `ManagerRole`
- L4: `ManagerIdentity`
- L5: `ManagerLink`
- L6: `DashboardMetric`
- L8: `MANAGER_ROLES`
- L9: `PERMISSIONS`
- L12: `MANAGER_LINKS`
- L20: `isManagerRole`
- L21: `normalizePermissions`
- L25: `canManage`
- L29: `requiredManagerPermission`
- L37: `safeManagerReturnTo`
- L46: `managerLoginHref`
- L47: `DASHBOARD_METRICS`
- L53: `metricTotal`
- L58: `ManagerSection`
- L60: `MANAGER_SECTIONS`
- L65: `managerPageInfo`
- L76: `activeManagerLink`
- L79: `managerInitials`
- L85: `DashboardOrder`
- L86: `DashboardAlert`
- L88: `kinds`
- L89: `dashboardRecentOrders`
- L96: `dashboardStockAlerts`
- L109: `dashboardAlertLabel`

## `web/src/lib/orders/order-presentation.ts`

16 lines. 

- L2: `Tone`
- L4: `orderTones`
- L5: `paymentTones`
- L6: `paymentLabels`
- L7: `orderTone`
- L8: `paymentTone`
- L9: `paymentLabel`
- L10: `paymentMethodLabel`
- L11: `trackingEvents`
- L15: `trackingDisagrees`
- L16: `cancellationBlocked`

## `web/src/lib/orders/orders-client.ts`

130 lines. 

- L2: `OrderStatus`
- L3: `PaymentStatus`
- L4: `OrderItem`
- L5: `OrderSummary`
- L6: `OrderEvent`
- L7: `OrderDetail`
- L8: `TrackingEvent`
- L9: `OrderTracking`
- L10: `OrderPage`
- L11: `OrdersClientContract`
- L21: `OrdersContractError`
- L26: `fail`
- L27: `money`
- L28: `maybeTimestamp`
- L29: `statuses`
- L30: `paymentStatuses`
- L31: `positiveId`
- L32: `pageNumber`
- L33: `checkedItem`
- L39: `checkedSummary`
- L49: `checkedHistory`
- L53: `checkedOrderPage`
- L60: `checkedOrderDetail`
- L73: `checkedTracking`
- L86: `checkedTrackingForOrder`
- L93: `orderStatusLabel`
- L98: `formatOrderDate`
- L99: `canRequestCancellation`
- L100: `createOrdersClient`

## `web/src/lib/route-query.ts`

49 lines. 

- L4: `CATALOG_SORTS`
- L5: `QUERY_KEYS`
- L16: `normalizedQuery`
- L31: `routeHref`
- L42: `safeMediaPath`

## `web/src/lib/shared/mutation-gate.ts`

15 lines. 

- L2: `createMutationGate`

## `web/src/lib/shared/resource-state.ts`

16 lines. 

- L1: `ResourceView`
- L2: `ResourceRecord`
- L4: `resourceScope`
- L5: `beginResource`
- L8: `finishResource`
- L9: `failResource`
- L10: `visibleResource`
- L16: `accessFailure`

## `web/src/lib/shared/use-mutation.ts`

19 lines. 

- L6: `useMutation`

## `web/src/lib/shared/use-resource.ts`

26 lines. 

- L5: `Options`
- L7: `useResource`

## `web/src/lib/shared/use-table-filters.ts`

11 lines. 

- L4: `useTableFilters`

## `web/src/lib/shared/wire-validation.ts`

55 lines. 

- L2: `isRecord`
- L5: `isArray`
- L8: `isString`
- L11: `isNonemptyString`
- L14: `isNullableString`
- L17: `isPositiveId`
- L20: `isNonnegativeInteger`
- L23: `isTimestamp`
- L26: `isMember`
- L30: `Pagination`
- L33: `isPagination`
- L38: `Page`
- L39: `isPage`
- L42: `isConsistentPage`
- L46: `isPositiveQuantity`
- L49: `isIdempotencyKey`
- L52: `readData`
- L53: `isDecimalString`

## `web/src/styles/account.css`

303 lines. 

- L3: `.ss-storefront .ss-account-page`
- L4: `.ss-storefront .ss-account-page *`
- L5: `.ss-storefront .ss-account-page :where(a,button,input,textarea):focus-visible`
- L6: `.ss-storefront .ss-account-heading`
- L7: `.ss-storefront .ss-account-eyebrow`
- L8: `.ss-storefront .ss-account-heading h1`
- L9: `.ss-storefront .ss-account-heading p`
- L10: `.ss-storefront .ss-account-heading-actions`

## `web/src/styles/auth.css`

197 lines. 

- L4: `:root`
- L27: `.ss-field-hint`
- L28: `.ss-field-error`
- L29: `.ss-page-pending`
- L30: `.ss-auth-route`
- L31: `.ss-auth-page`
- L40: `.ss-auth-page *, .ss-auth-page *::before, .ss-auth-page *::after`
- L41: `.ss-auth-page a`

## `web/src/styles/base.css`

1131 lines. 

- L4: `:root`
- L53: `.text-secondary,`
- L54: `.text-muted`
- L58: `.text-smartstock`
- L62: `.page-shell`
- L72: `.summary-panel,`
- L73: `.surface-card,`
- L74: `.category-card,`

## `web/src/styles/customer.css`

791 lines. 

- L4: `.ss-storefront`
- L11: `.ss-storefront *, .ss-storefront *::before, .ss-storefront *::after`
- L12: `.ss-storefront-width`
- L13: `.ss-storefront :where(a,button,input,select,textarea):focus-visible`
- L14: `.ss-visually-hidden`
- L15: `.ss-storefront-header`
- L16: `.ss-storefront-utility`
- L17: `.ss-storefront-utility .ss-storefront-width`

## `web/src/styles/manager-workspace.css`

745 lines. 

- L4: `.ss-manager-workspace`
- L10: `.ss-manager-workspace *, .ss-manager-workspace *::before,.ss-manager-workspace *::after`
- L11: `.ss-manager-workspace :where(a,button,input,select,textarea):focus-visible`
- L12: `.ss-manager-workspace a`
- L13: `.ss-manager-sidebar`
- L14: `.ss-manager-brand-row`
- L15: `.ss-manager-brand`
- L16: `.ss-manager-brand:hover`

## `web/src/styles/tokens.css`

19 lines. 

- L2: `:root`

