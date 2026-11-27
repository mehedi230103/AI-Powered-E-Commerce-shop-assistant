#!/usr/bin/env python3
"""N14 read-only protected-source and route-file audit; no network or test records."""
from __future__ import annotations
import argparse
import hashlib
import zipfile
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SNAP = ROOT / 'web/compatibility/frozen-baseline-sha256.json'
ROUTES = ROOT / 'web/compatibility/route-api-parity.json'
sys.path.insert(0, str(ROOT / 'scripts'))
from legacy_archive import verified_archive


def audit() -> dict:
    protected = json.loads(SNAP.read_text(encoding='utf-8'))
    mismatched = []
    try:
        with verified_archive() as archive:
            for rel, expected in protected.items():
                digest = hashlib.sha256(archive.read(rel)).hexdigest()
                if digest != expected:
                    mismatched.append(rel)
    except (OSError, ValueError, KeyError, zipfile.BadZipFile):
        mismatched = list(protected)  # Fail closed if the bundle cannot be authenticated.
    mappings = json.loads(ROUTES.read_text(encoding='utf-8'))
    unique_routes = sorted({row['next'] for row in mappings})
    missing_routes = []
    for route in unique_routes:
        parts = route.strip('/').split('/') if route != '/' else []
        page = ROOT / 'web/src/app'
        section = 'manager' if parts and parts[0] == 'manager' else 'customer'
        if section == 'manager':
            parts = parts[1:]
            # Login is outside the manager (workspace) route group.
            page = page / 'manager'
            page = page if parts == ['login'] else page / '(workspace)'
        else:
            page = page / '(customer)'
        page = page.joinpath(*parts, 'page.tsx')
        if not page.is_file():
            missing_routes.append(route)
    return {
        'protected_files': len(protected),
        'protected_unchanged': len(protected) - len(mismatched),
        'protected_modified_or_missing': mismatched,
        'mapped_entries': len(mappings),
        'unique_next_routes': len(unique_routes),
        'unimplemented_page_files': missing_routes,
        'passed': not mismatched and not missing_routes,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--json-output')
    args = parser.parse_args()
    report = audit()
    encoded = json.dumps(report, indent=2)
    print(encoded)
    if args.json_output:
        Path(args.json_output).write_text(encoded + '\n', encoding='utf-8')
    return 0 if report['passed'] else 1


if __name__ == '__main__':
    sys.exit(main())
