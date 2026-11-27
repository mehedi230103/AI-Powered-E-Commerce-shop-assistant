"""Make explicit location-specific security header contracts machine-checkable."""
import re
import unittest
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / 'deploy/local'


def location_block(src: str, selector: str) -> str:
    m = re.search(r'location\s+' + re.escape(selector) + r'\s*\{([^{}]*)\}', src)
    if not m:
        raise AssertionError(f'Location {selector} not found')
    return m.group(1)


class GatewayConfigTests(unittest.TestCase):
    def test_candidate_cache_locations_reassert_security_headers(self):
        source = (BASE / 'nginx.next.conf').read_text()
        for selector in ('/api/', '= /index.html', '= /manager.html',
                         '= /legacy-route-bridge.mjs'):
            with self.subTest(selector=selector):
                block = location_block(source, selector)
                self.assertIn('add_header Cache-Control', block)
                self.assertIn('add_header X-Content-Type-Options "nosniff" always;', block)
                self.assertIn('add_header X-Frame-Options "DENY" always;', block)
                self.assertIn('add_header Referrer-Policy "strict-origin-when-cross-origin" always;', block)

    def test_rollback_api_reasserts_nosniff(self):
        src = (BASE / 'nginx.rollback-gateway.conf').read_text()
        api = location_block(src, '/api/')
        self.assertIn('add_header Cache-Control', api)
        self.assertIn('add_header X-Content-Type-Options "nosniff" always;', api)


if __name__ == '__main__':
    unittest.main()
