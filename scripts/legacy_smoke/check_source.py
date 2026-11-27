#!/usr/bin/env python3
"""Offline artifact contract checks; never connects to a database or changes data."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from legacy_archive import verified_archive

REQUIRED = [
    'backend/app/main.py', 'backend/alembic/versions/0012_customer_ai_conversations.py',
    'backend/alembic/versions/0011_mvp_cod_checkout_requests.py',
    'backend/app/api/v1/endpoints/orders.py',
    'backend/app/api/v1/endpoints/customer_assistant.py',
    'frontend/index.html', 'frontend/manager.html', 'frontend/config.js',
    'frontend/assets/js/app.mjs', 'frontend/assets/js/manager-app.mjs',
    'frontend/assets/js/customer-api.mjs',
    'deploy/local/compose.yaml', 'deploy/local/Dockerfile.api',
    'deploy/local/Dockerfile.frontend', 'deploy/local/nginx.conf',
    'deploy/local/bootstrap-empty-db.sh',
    'scripts/legacy_smoke/smoke_http.py',
]

def check() -> dict:
    issues = []
    try:
        with verified_archive() as archive:
            names = set(archive.namelist())
            issues.extend(f'missing: {relative}' for relative in REQUIRED if not (relative in names if relative.startswith('frontend/') else (ROOT / relative).is_file()))
            if hashlib.sha256(archive.read('assets/css/style.css')).digest() != hashlib.sha256(archive.read('frontend/assets/css/storefront-theme.css')).digest():
                issues.append('the customer stylesheet differs from the original legacy SmartStock theme')
    except (OSError, ValueError, KeyError, zipfile.BadZipFile):
        issues.append('legacy archive unavailable or invalid')
    for relative in ('backend/.env', 'deploy/local/.env'):
        if (ROOT / relative).exists():
            issues.append(f'private environment file must not be shipped: {relative}')
    yml = ROOT / 'deploy/local/compose.yaml'
    if yml.exists():
        content = yml.read_text()
        if '127.0.0.1:' not in content:
            issues.append('demo frontend must remain bound to loopback by default')
        if 'postgres:' not in content:
            issues.append('missing PostgreSQL service')
    proxy = ROOT / 'deploy/local/nginx.conf'
    if proxy.exists() and 'window.location.origin' not in proxy.read_text():
        issues.append('production static config must use same-origin API URL')
    return {'pass': not issues, 'checks': len(REQUIRED) + 5, 'issues': issues}

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--json-output')
    args = p.parse_args()
    result = check()
    output = json.dumps(result, indent=2)
    print(output)
    if args.json_output:
        Path(args.json_output).write_text(output + '\n')
    raise SystemExit(0 if result['pass'] else 1)
