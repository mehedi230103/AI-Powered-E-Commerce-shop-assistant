import { readStyleSection } from './style-sections.mjs';
import test from 'node:test';
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { readFile, readdir } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import { dirname, join, resolve } from 'node:path';

const here = dirname(fileURLToPath(import.meta.url));
const project = resolve(here, '../..');
const next = resolve(here, '..');
const read = async p => readFile(p, 'utf8');
const digest = bytes => createHash('sha256').update(bytes).digest('hex');
const legacy = (...args) => execFileSync(process.env.PYTHON || (process.platform === 'win32' ? 'python' : 'python3'),
  [join(project,'scripts/legacy_archive.py'), ...args], {maxBuffer: 8 * 1024 * 1024});

test('all frozen legacy PHP, legacy theme and static frontend bytes are unchanged', async () => {
  const manifest = JSON.parse(await read(join(next,'compatibility/frozen-baseline-sha256.json')));
  assert.ok(Object.keys(manifest).length >= 90);
  const result = JSON.parse(legacy('verify'));
  assert.equal(result.frozen_files, Object.keys(manifest).length);
  assert.equal(result.passed, true);
});

test('R05 active base sections are byte-for-byte legacy originals minus audited removals', async () => {
  const audit = JSON.parse(await read(join(project,'docs/history/r05-css-pruning.json')));
  for (const name of ['storefront-theme.css','app.css','manager.css']) {
    const original = legacy('read',`frontend/assets/css/${name}`);
    const entry = audit.sections[name];
    assert.equal(digest(original),entry.original_sha256,name);
    const kept = []; let cursor = 0;
    for (const [start,end] of entry.removed_byte_ranges) {
      assert.ok(Number.isSafeInteger(start) && Number.isSafeInteger(end) && start >= cursor && end > start && end <= original.length,name);
      kept.push(original.subarray(cursor,start));cursor=end;
    }
    kept.push(original.subarray(cursor));
    assert.deepEqual(Buffer.from(readStyleSection(name)),Buffer.concat(kept),name);
    assert.equal(digest(readStyleSection(name)),entry.active_sha256,name);
  }
  assert.equal(digest(readStyleSection('migration.css')),audit.sections['migration.css'].active_sha256);
});

test('migration matrix covers both customer and manager original routes', async () => {
  const routes = JSON.parse(await read(join(next,'compatibility/route-api-parity.json')));
  assert.equal(routes.length,22);
  assert.equal(routes.filter(x => x.domain === 'customer').length,13);
  assert.equal(routes.filter(x => x.domain === 'manager').length,9);
  assert.ok(routes.every(x => ['n02_shell_scaffolded','n03_auth_integrated','n03_auth_guarded','n04_catalog_integrated','n05_cart_quote_integrated','n06_addresses_serviceability_integrated','n06_delivery_cod_integrated','n07_orders_tracking_integrated','n08_assistant_api_integrated','n09_manager_auth_integrated','n09_manager_dashboard_integrated','n10_catalog_admin_integrated','n10_metadata_n11_variant_images_pending','n11_catalog_variant_image_admin_integrated','n12_inventory_admin_integrated','n13_source_implemented'].includes(x.status)));
  assert.equal(routes.filter(x => x.status === 'n03_auth_integrated').length,4);
  assert.ok(routes.filter(x => x.status === 'n03_auth_guarded').every(x => x.data_status === 'not_migrated'));
  assert.ok(routes.every(x=>x.legacy && x.next && x.part && x.api.length));
  assert.ok(routes.some(x => x.next === '/checkout' && x.part === 'N06'));
  assert.ok(routes.some(x => x.next === '/manager/delivery' && x.part === 'N13'));
});

test('App Router and exact pinned dependencies are present', async () => {
  const pkg = JSON.parse(await read(join(next,'package.json')));
  assert.equal(pkg.dependencies.next,'16.4.6');
  assert.equal(pkg.dependencies.react,'19.3.1');
  assert.equal(pkg.dependencies['react-dom'],'19.3.1');
  assert.equal(pkg.scripts.typecheck,'tsc --noEmit');
  assert.equal(pkg.scripts.lint,'eslint .');
  assert.ok((await readdir(join(next,'src/app/(customer)'))).includes('page.tsx'));
  const conf = await read(join(next,'next.config.ts'));
  assert.match(conf,/apiRewrite\(upstream\)/);
  assert.doesNotMatch(conf,/NEXT_PUBLIC_.*ORIGIN/);
});

test('UI08 retains business-ordering purpose and live catalog, replacing frozen foundation hero copy', async () => {
  const home = await read(join(next,'src/app/(customer)/page.tsx'));
  const original = legacy('read','frontend/assets/js/app.mjs').toString('utf8');
  assert.match(original,/Simple product ordering for business customers/); // legacy baseline is still preserved.
  for (const term of ['catalog.categories()',"catalog.products({page:1,pageSize:8,sortBy:'featured'})",'ss-home-title', 'ProductTile', 'CategoryCard', 'Promise.allSettled', 'ss-home-hero']) {
    assert.ok(home.includes(term),term);
  }
  assert.doesNotMatch(home,/hardcoded product|Fake product|mockProducts|Math\.random/i);
});

test('deployment is not prematurely cut over to Next.js', async () => {
  const compose=await read(join(project,'deploy/local/compose.yaml'));
  assert.match(compose,/Dockerfile.frontend/);
  assert.doesNotMatch(compose,/web/);
});
