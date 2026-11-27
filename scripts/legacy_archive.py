#!/usr/bin/env python3
"""Verify or read the historical source bundle without restoring it into active code."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import stat
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / 'legacy/source.zip'
CHECKSUM = ROOT / 'legacy/source.sha256'
FROZEN = ROOT / 'web/compatibility/frozen-baseline-sha256.json'


def verified_archive() -> zipfile.ZipFile:
    if hashlib.sha256(BUNDLE.read_bytes()).hexdigest() != CHECKSUM.read_text().strip():
        raise ValueError('Legacy archive SHA-256 mismatch')
    archive = zipfile.ZipFile(BUNDLE)
    try:
        names = archive.namelist()
        if len(names) != len(set(names)):
            raise ValueError('Duplicate archive paths')
        for info in archive.infolist():
            path = PurePosixPath(info.filename)
            if (path.is_absolute() or '..' in path.parts or not path.parts or '\\' in info.filename
                    or ':' in info.filename or info.is_dir() or stat.S_ISLNK(info.external_attr >> 16)):
                raise ValueError(f'Unsafe archive path: {info.filename}')
        frozen = json.loads(FROZEN.read_text(encoding='utf-8'))
        for name, digest in frozen.items():
            if hashlib.sha256(archive.read(name)).hexdigest() != digest:
                raise ValueError(f'Frozen source changed: {name}')
        if archive.testzip() is not None:
            raise ValueError('Legacy archive CRC mismatch')
        return archive
    except Exception:
        archive.close()
        raise


def read_legacy(name: str) -> bytes:
    with verified_archive() as archive:
        return archive.read(name)


def extract_legacy(destination: Path, frontend_only: bool = False) -> int:
    destination = destination.resolve()
    if destination == ROOT or ROOT in destination.parents:
        raise ValueError('Extract outside the active repository, not into its source tree')
    if destination.exists() and (not destination.is_dir() or any(destination.iterdir())):
        raise ValueError('Destination must be absent or an empty directory')
    with verified_archive() as archive:
        names = [n for n in archive.namelist() if not frontend_only or n.startswith('frontend/')]
        destination.mkdir(parents=True, exist_ok=True)
        for name in names:
            target = destination / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(archive.read(name))
        return len(names)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('verify')
    read = sub.add_parser('read')
    read.add_argument('name')
    extract = sub.add_parser('extract')
    extract.add_argument('destination', type=Path)
    extract.add_argument('--frontend-only', action='store_true')
    args = parser.parse_args()
    try:
        if args.command == 'verify':
            with verified_archive() as archive:
                print(json.dumps({'files': len(archive.namelist()), 'frozen_files': len(json.loads(FROZEN.read_text())), 'passed': True}))
        elif args.command == 'read':
            sys.stdout.buffer.write(read_legacy(args.name))
        else:
            print(f'Extracted {extract_legacy(args.destination, args.frontend_only)} verified files.')
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as exc:
        print(f'Legacy archive check failed: {exc}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
