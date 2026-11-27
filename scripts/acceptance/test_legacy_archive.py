"""S01 archive integrity and restore safety; no application writes."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import zipfile
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import legacy_archive as legacy


class LegacyArchiveTests(unittest.TestCase):
    def test_full_restore_matches_frozen_manifest(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            count = legacy.extract_legacy(root)
            with legacy.verified_archive() as archive:
                self.assertEqual(count, len(archive.namelist()))
                for name in archive.namelist():
                    self.assertEqual((root / name).read_bytes(), archive.read(name))
            for name, digest in json.loads(legacy.FROZEN.read_text()).items():
                self.assertEqual(hashlib.sha256((root / name).read_bytes()).hexdigest(), digest)

    def test_rollback_restore_contains_only_static_frontend(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            count = legacy.extract_legacy(root, frontend_only=True)
            self.assertGreater(count, 0)
            self.assertEqual({p.name for p in root.iterdir()}, {'frontend'})
            self.assertTrue((root / 'frontend/index.html').is_file())
            self.assertFalse(list(root.rglob('*.php')))

    def test_rejects_nonempty_or_active_destination(self):
        with self.assertRaises(ValueError):
            legacy.extract_legacy(legacy.ROOT / 'legacy-restore')
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'keep.txt').write_text('keep')
            with self.assertRaises(ValueError):
                legacy.extract_legacy(root)
            self.assertEqual((root / 'keep.txt').read_text(), 'keep')

    def test_checksum_mismatch_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            bundle = Path(folder) / 'source.zip'
            bundle.write_bytes(legacy.BUNDLE.read_bytes() + b'tampered')
            with patch.object(legacy, 'BUNDLE', bundle):
                with self.assertRaisesRegex(ValueError, 'SHA-256 mismatch'):
                    legacy.verified_archive()

    def test_unsafe_path_is_rejected_even_with_matching_checksum(self):
        with tempfile.TemporaryDirectory() as folder:
            bundle = Path(folder) / 'source.zip'
            checksum = Path(folder) / 'source.sha256'
            with zipfile.ZipFile(bundle, 'w') as archive:
                archive.writestr('../outside.txt', 'unsafe')
            checksum.write_text(hashlib.sha256(bundle.read_bytes()).hexdigest())
            with patch.object(legacy, 'BUNDLE', bundle), patch.object(legacy, 'CHECKSUM', checksum):
                with self.assertRaisesRegex(ValueError, 'Unsafe archive path'):
                    legacy.verified_archive()


if __name__ == '__main__':
    unittest.main()
