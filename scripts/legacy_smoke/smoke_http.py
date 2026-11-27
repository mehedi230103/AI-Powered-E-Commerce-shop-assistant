#!/usr/bin/env python3
"""Read-only HTTP acceptance probe for a running, migrated eShop Assistant MVP.

Use against a disposable/local demo deployment. Does not create accounts or orders.
Returns nonzero on any failed check. Does not hide failures as skips.
"""
from __future__ import annotations

import argparse
import json
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin
from urllib.request import Request, urlopen


def get(base: str, path: str) -> tuple[int, str, dict[str, str]]:
    req = Request(urljoin(base.rstrip('/') + '/', path.lstrip('/')), headers={'Accept': 'application/json, text/html, */*'})
    try:
        with urlopen(req, timeout=6) as response:
            return response.status, response.read(250_000).decode('utf-8', 'replace'), dict(response.headers.items())
    except HTTPError as error:
        return error.code, error.read(100_000).decode('utf-8', 'replace'), dict(error.headers.items())


def run(base: str) -> list[dict]:
    results: list[dict] = []
    checks = [
        ('customer storefront', '/', 200, ('SmartStock',)),
        ('manager workspace', '/manager.html', 200, ('Manager',)),
        ('runtime API configuration', '/config.js', 200, ('/api/v1',)),
        ('customer ES module', '/assets/js/app.mjs', 200, ('from ',)),
        ('manager ES module', '/assets/js/manager-app.mjs', 200, ('from ',)),
        ('API liveness', '/api/v1/health/live', 200, ('"ok"',)),
        ('PostgreSQL readiness', '/api/v1/health/ready', 200, ('"ok"',)),
        ('customer orders require login', '/api/v1/customers/me/orders', (401, 403), ()),
        ('manager orders require login', '/api/v1/admin/orders', (401, 403), ()),
    ]
    for label, path, expected, substrings in checks:
        try:
            status, body, headers = get(base, path)
            expected_codes = expected if isinstance(expected, tuple) else (expected,)
            ok = status in expected_codes and all(part.lower() in body.lower() for part in substrings)
            if path.endswith('.mjs'):
                ok = ok and ('javascript' in headers.get('Content-Type', '').lower())
            results.append({'check': label, 'pass': bool(ok), 'http_status': status})
        except (OSError, ValueError, URLError) as error:
            results.append({'check': label, 'pass': False, 'error_type': type(error).__name__})
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base-url', default='http://127.0.0.1:8080', help='Demo frontend origin')
    parser.add_argument('--json-output', help='Optional file for redacted results')
    args = parser.parse_args()
    result = {'base_url': args.base_url, 'checks': run(args.base_url)}
    result['passed'] = sum(x['pass'] for x in result['checks'])
    result['failed'] = len(result['checks']) - result['passed']
    print(json.dumps(result, indent=2))
    if args.json_output:
        from pathlib import Path
        Path(args.json_output).write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    return 1 if result['failed'] else 0


if __name__ == '__main__':
    sys.exit(main())
