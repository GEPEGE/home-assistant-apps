import importlib.util
import tempfile
import unittest
from unittest.mock import patch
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

    def test_nested_restore_permissions_and_content(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            nested = root / 'appendonlydir'
            nested.mkdir()
            payload = nested / 'appendonly.aof'
            payload.write_text('preserved redis data')
            with patch.object(b.os, 'chown') as chown:
                b.repair_storage_permissions(root)
            self.assertEqual(chown.call_count, 3)
            for call in chown.call_args_list:
                self.assertEqual(call.args[1:], (1000, 1000))
                self.assertFalse(call.kwargs['follow_symlinks'])
            self.assertEqual(nested.stat().st_mode & 0o777, 0o750)
            self.assertEqual(payload.stat().st_mode & 0o777, 0o640)
            self.assertEqual(payload.read_text(), 'preserved redis data')

    def test_storage_symlink_rejected_before_changes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'escape').symlink_to('/tmp')
            with patch.object(b.os, 'chown') as chown:
                with self.assertRaises(ValueError):
                    b.repair_storage_permissions(root)
                chown.assert_not_called()


if __name__ == '__main__':
    unittest.main()
