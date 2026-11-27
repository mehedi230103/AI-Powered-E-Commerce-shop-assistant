-- Optional demo data. Run manually against a disposable local database only,
-- after initializing its schema. Re-running it does not restock existing batches.
BEGIN;

CREATE TEMP TABLE demo_catalog (
    category_name text, category_slug text, product_name text, product_slug text,
    description text, variant_name text, sku text, unit_code text,
    price numeric(12, 2), quantity numeric(12, 3)
) ON COMMIT DROP;

INSERT INTO demo_catalog VALUES
    ('Fresh Produce', 'demo-fresh-produce', 'Fresh Tomatoes', 'demo-fresh-tomatoes', 'Fresh tomatoes for everyday cooking.', '1 kg', 'DEMO-TOMATO-1KG', 'kg', 120, 50),
    ('Fresh Produce', 'demo-fresh-produce', 'Potatoes', 'demo-potatoes', 'Versatile potatoes for family meals.', '1 kg', 'DEMO-POTATO-1KG', 'kg', 60, 80),
    ('Fresh Produce', 'demo-fresh-produce', 'Bananas', 'demo-bananas', 'Fresh bananas, sold by the dozen.', '1 dozen', 'DEMO-BANANA-DOZEN', 'dozen', 140, 30),
    ('Pantry Essentials', 'demo-pantry-essentials', 'Miniket Rice', 'demo-miniket-rice', 'Fine grain rice for everyday meals.', '1 kg', 'DEMO-RICE-1KG', 'kg', 90, 100),
    ('Pantry Essentials', 'demo-pantry-essentials', 'Red Lentils', 'demo-red-lentils', 'Red lentils for dal and soups.', '1 kg', 'DEMO-LENTIL-1KG', 'kg', 160, 60),
    ('Pantry Essentials', 'demo-pantry-essentials', 'Soybean Oil', 'demo-soybean-oil', 'Cooking oil for everyday use.', '1 litre', 'DEMO-OIL-1L', 'l', 190, 40),
    ('Dairy and Eggs', 'demo-dairy-and-eggs', 'Fresh Milk', 'demo-fresh-milk', 'Milk for drinking and cooking.', '1 litre', 'DEMO-MILK-1L', 'l', 110, 35),
    ('Dairy and Eggs', 'demo-dairy-and-eggs', 'Chicken Eggs', 'demo-chicken-eggs', 'Chicken eggs, sold by the dozen.', '1 dozen', 'DEMO-EGGS-DOZEN', 'dozen', 155, 45),
    ('Beverages', 'demo-beverages', 'Drinking Water', 'demo-drinking-water', 'Bottled drinking water.', '1 litre', 'DEMO-WATER-1L', 'l', 30, 70),
    ('Beverages', 'demo-beverages', 'Orange Juice', 'demo-orange-juice', 'Orange juice for a refreshing drink.', '1 litre', 'DEMO-JUICE-1L', 'l', 220, 25);

INSERT INTO categories (name, slug, is_featured)
SELECT DISTINCT category_name, category_slug, true FROM demo_catalog
ON CONFLICT (slug) DO NOTHING;

INSERT INTO products (category_id, name, slug, description, is_featured)
SELECT c.id, d.product_name, d.product_slug, d.description, true
FROM demo_catalog d JOIN categories c ON c.slug = d.category_slug
ON CONFLICT (slug) DO NOTHING;

INSERT INTO product_variants (product_id, sku, variant_name, unit_code, price, reorder_level, is_default)
SELECT p.id, d.sku, d.variant_name, d.unit_code, d.price, 5, true
FROM demo_catalog d JOIN products p ON p.slug = d.product_slug
ON CONFLICT DO NOTHING;

WITH new_batches AS (
    INSERT INTO inventory_batches (variant_id, batch_code, received_quantity, remaining_quantity, supplier_reference)
    SELECT v.id, 'DEMO-OPENING', d.quantity, d.quantity, 'Demo seed data'
    FROM demo_catalog d
    JOIN products p ON p.slug = d.product_slug
    JOIN product_variants v ON v.product_id = p.id AND v.sku = d.sku
    ON CONFLICT DO NOTHING
    RETURNING id, variant_id, received_quantity
)
INSERT INTO inventory_movements (variant_id, batch_id, movement_type, quantity_delta, quantity_after, reason)
SELECT variant_id, id, 'opening_balance', received_quantity, received_quantity, 'Demo seed data'
FROM new_batches;

COMMIT;
