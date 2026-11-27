#!/usr/bin/env python3
"""Verify S02 companion without extracting it."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile


def verify(path, manifest_path):
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if hashlib.sha256(path.read_bytes()).hexdigest() != manifest["sha256"]:
        raise ValueError("Archive SHA-256 mismatch")
    expected = manifest["files"]
    with zipfile.ZipFile(path) as archive:
        names = archive.namelist()
        if len(names) != len(expected) or set(names) != set(expected):
            raise ValueError("Archive member list mismatch")
        if archive.testzip() is not None:
            raise ValueError("Archive CRC mismatch")
        for name, digest in expected.items():
            if hashlib.sha256(archive.read(name)).hexdigest() != digest:
                raise ValueError(f"File hash mismatch: {name}")
    return len(expected)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    try:
        count = verify(args.archive, Path(__file__).resolve().parents[1] / "docs/history/history-manifest.json")
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as exc:
        parser.exit(1, f"Verification failed: {exc}\n")
    print(f"Verified {count} historical files and archive SHA-256.")
