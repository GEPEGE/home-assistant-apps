import importlib.util
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location('bootstrap', Path(__file__).resolve().parents[1] / 'yamtrack/bootstrap.py')
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)


class BootstrapTests(unittest.TestCase):
    def test_origins_and_registration(self):
        env = b.environment({'origins': ['http://ha.local:8100/', 'https://tv.example.com'], 'registration': False})
        self.assertEqual(env['URLS'], 'http://ha.local:8100,https://tv.example.com')
        self.assertEqual(env['ALLOWED_HOSTS'], 'ha.local,tv.example.com,localhost,127.0.0.1')
        self.assertEqual(env['REGISTRATION'], 'False')
        self.assertEqual(env['REDIS_URL'], 'redis://127.0.0.1:6379/0')

    def test_invalid_origins(self):
        for origin in ['http://*.example.com', 'http://user:pass@ha.local', 'http://ha.local/path', 'http://ha.local?x=1', 'http://ha.local#x', 'http://ha.local:99999', 'http://ha.local\n', 'ftp://ha.local', 4]:
            with self.subTest(origin=origin), self.assertRaises((ValueError, TypeError)):
                b.environment({'origins': [origin]})
        with self.assertRaises(ValueError):
            b.environment({'origins': []})

    def test_invalid_timezone_and_boolean(self):
        with self.assertRaises(Exception):
            b.environment({'origins': ['http://localhost'], 'timezone': 'Not/A_Timezone'})
        with self.assertRaises(ValueError):
            b.environment({'origins': ['http://localhost'], 'registration': 'false'})

    def test_secret_survives_restart(self):
        with tempfile.TemporaryDirectory() as directory:
            data = Path(directory)
            first = b.persistent_secret(data)
            self.assertEqual(first, b.persistent_secret(data))
            self.assertGreaterEqual(len(first), 50)
            self.assertEqual((data / 'django-secret').stat().st_mode & 0o777, 0o600)
            (data / 'django-secret').write_text('invalid')
            with self.assertRaises(ValueError):
                b.persistent_secret(data)
            self.assertEqual((data / 'django-secret').read_text(), 'invalid')

    def test_database_link_preserves_data(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            app, data = root / 'app', root / 'data'
            app.mkdir()
            (app / 'db').mkdir()
            target = b.database_link(app, data)
            (target / 'marker').write_text('persist')
            b.database_link(app, data)
            self.assertEqual((app / 'db/marker').read_text(), 'persist')

    def test_database_refuses_existing_data(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            app = root / 'app'
            (app / 'db').mkdir(parents=True)
            (app / 'db/important').write_text('keep')
            with self.assertRaises(ValueError):
                b.database_link(app, root / 'data')
            self.assertEqual((app / 'db/important').read_text(), 'keep')


if __name__ == '__main__':
    unittest.main()
