-- Optional, fictional store configuration for a disposable demo database.
-- Does not overwrite existing records and may be run more than once.
BEGIN;

INSERT INTO delivery_zones (name, code, description, delivery_fee, free_delivery_threshold)
VALUES
    ('Demo Dhaka', 'DEMO-DHAKA', 'Example delivery zone for local testing.', 60, 1500),
    ('Demo Chattogram', 'DEMO-CHATTOGRAM', 'Example delivery zone for local testing.', 80, 2000)
ON CONFLICT (code) DO NOTHING;

INSERT INTO delivery_zone_coverages (delivery_zone_id, city_key)
SELECT z.id, d.city_key
FROM (VALUES ('DEMO-DHAKA', 'dhaka'), ('DEMO-CHATTOGRAM', 'chattogram')) AS d(code, city_key)
JOIN delivery_zones z ON z.code = d.code
ON CONFLICT DO NOTHING;

INSERT INTO delivery_slots (label, start_time, end_time, max_orders)
SELECT d.label, d.start_time::time, d.end_time::time, d.max_orders
FROM (VALUES
    ('Demo morning', '09:00', '12:00', 30),
    ('Demo afternoon', '13:00', '16:00', 30),
    ('Demo evening', '17:00', '20:00', 30)
) AS d(label, start_time, end_time, max_orders)
WHERE NOT EXISTS (SELECT 1 FROM delivery_slots s WHERE s.label = d.label);

INSERT INTO delivery_zone_slots (delivery_zone_id, delivery_slot_id)
SELECT z.id, s.id FROM delivery_zones z CROSS JOIN delivery_slots s
WHERE z.code IN ('DEMO-DHAKA', 'DEMO-CHATTOGRAM')
  AND s.label IN ('Demo morning', 'Demo afternoon', 'Demo evening')
ON CONFLICT DO NOTHING;

INSERT INTO coupons (code, description, discount_type, discount_value, minimum_order_amount, per_user_limit)
VALUES ('DEMO10', 'Demo discount: 10 percent off orders of at least BDT 500.', 'percentage', 10, 500, 1)
ON CONFLICT DO NOTHING;

INSERT INTO knowledge_articles (slug, title, category, content, is_published, published_at)
VALUES
    ('demo-ordering', 'How to place a demo order', 'Orders', 'Choose products, add them to your cart, and follow the checkout steps.', true, now()),
    ('demo-delivery', 'Demo delivery information', 'Delivery', 'Delivery fees and available time slots are shown during checkout.', true, now()),
    ('demo-payment', 'Demo payment information', 'Payment', 'Available payment options are shown during checkout.', true, now())
ON CONFLICT (slug) DO NOTHING;

COMMIT;
