import importlib.util
import pathlib
import unittest
from unittest.mock import patch

SCRIPT = pathlib.Path(__file__).resolve().parents[1] / 'smoke_http.py'
spec = importlib.util.spec_from_file_location('mvp11_smoke', SCRIPT)
smoke = importlib.util.module_from_spec(spec)
spec.loader.exec_module(smoke)

class SmokeContractTests(unittest.TestCase):
    def test_complete_healthy_deployment(self):
        def response(_base, path):
            if path == '/config.js': return 200, "window.ESHOP_API_BASE = window.location.origin + '/api/v1'", {'Content-Type': 'application/javascript'}
            if path.endswith('.mjs'): return 200, 'import { x } from "./x.mjs";\n', {'Content-Type': 'application/javascript'}
            if path.endswith('/health/live') or path.endswith('/health/ready'): return 200, '{"status":"ok"}', {'Content-Type': 'application/json'}
            if path in ('/api/v1/customers/me/orders', '/api/v1/admin/orders'): return 401, '{}', {}
            return 200, '<html><title>SmartStock Manager</title>SmartStock</html>', {'Content-Type': 'text/html'}
        with patch.object(smoke, 'get', side_effect=response):
            results = smoke.run('http://localhost:8080')
        self.assertEqual(len(results), 9)
        self.assertTrue(all(i['pass'] for i in results))

    def test_protected_data_exposure_is_failure(self):
        with patch.object(smoke, 'get', return_value=(200,'{"items":[]}',{})):
            results = smoke.run('http://localhost:8080')
        self.assertFalse(next(i['pass'] for i in results if i['check'] == 'manager orders require login'))

    def test_database_readiness_failure_is_not_ignored(self):
        def response(_base,path):
            if path.endswith('/ready'): return 503,'{"detail":"Database unavailable"}',{}
            return 200,'SmartStock Manager /api/v1 from {"status":"ok"}',{'Content-Type':'application/javascript'}
        with patch.object(smoke, 'get', side_effect=response):
            results = smoke.run('http://localhost:8080')
        self.assertFalse(next(i['pass'] for i in results if i['check']=='PostgreSQL readiness'))

    def test_es_module_requires_javascript_mime(self):
        def response(_base,path):
            return 200,'SmartStock Manager /api/v1 from {"status":"ok"}',{'Content-Type':'application/octet-stream'}
        with patch.object(smoke, 'get', side_effect=response):
            results = smoke.run('http://localhost:8080')
        self.assertFalse(next(i['pass'] for i in results if i['check']=='customer ES module'))

if __name__ == '__main__': unittest.main()
