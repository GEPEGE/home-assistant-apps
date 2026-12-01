"""Build-independent Docker smoke test: startup, migrations and persistent restart."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import urllib.request
import uuid


def docker(*args):
    return subprocess.check_output(['docker', *args], text=True).strip()


def wait_ready(name):
    port = json.loads(docker('inspect', name))[0]['NetworkSettings']['Ports']['8000/tcp'][0]['HostPort']
    for _ in range(120):
        try:
            with urllib.request.urlopen(f'http://127.0.0.1:{port}/health/', timeout=2) as response:
                if response.status == 200:
                    return
        except Exception:
            pass
        if docker('inspect', '-f', '{{.State.Running}}', name) != 'true':
            raise RuntimeError('Container exited before becoming healthy')
        time.sleep(2)
    raise RuntimeError('Health endpoint did not become ready')


name = 'yamtrack-smoke-' + uuid.uuid4().hex[:10]
with tempfile.TemporaryDirectory() as directory:
    data = Path(directory)
    (data / 'options.json').write_text(json.dumps({'timezone': 'UTC', 'origins': ['http://localhost:8100'], 'registration': True}))
    try:
        docker('volume', 'create', name)
        docker('create', '--name', name, '-p', '127.0.0.1::8000', '-v', f'{name}:/data', sys.argv[1])
        docker('cp', str(data / 'options.json'), f'{name}:/data/options.json')
        docker('start', name)
        wait_ready(name)
        secret = docker('exec', name, 'cat', '/data/django-secret')
        docker('exec', name, 'python', '-c', "import socket; socket.create_connection(('127.0.0.1',6379),5).close()")
        docker('exec', name, '/yamtrack/.venv/bin/python', 'manage.py', 'shell', '-c', "from django.contrib.auth import get_user_model; get_user_model().objects.create_user(username='persistence_probe',password='smoke-only-password')")
        docker('restart', name)
        wait_ready(name)
        assert docker('exec', name, 'cat', '/data/django-secret') == secret
        docker('exec', name, '/yamtrack/.venv/bin/python', 'manage.py', 'shell', '-c', "from django.contrib.auth import get_user_model; assert get_user_model().objects.filter(username='persistence_probe').exists()")
        # Cold snapshot, later mutation, then restoration with root-owned data.
        docker('stop', name)
        docker('volume', 'create', name + '-backup')
        def helper(command):
            return docker('run', '--rm', '--entrypoint', 'sh', '-v', f'{name}:/data',
                          '-v', f'{name}-backup:/backup', sys.argv[1], '-c', command)
        helper('tar -C /data -cf /backup/data.tar .')
        docker('start', name)
        wait_ready(name)
        docker('exec', name, '/yamtrack/.venv/bin/python', 'manage.py', 'shell', '-c', "from django.contrib.auth import get_user_model; get_user_model().objects.create_user(username='after_backup',password='smoke-only-password')")
        docker('stop', name)
        helper('find /data -mindepth 1 -delete && tar -C /data -xf /backup/data.tar && chown -R 0:0 /data/db /data/redis && chmod -R u+rwX,go-rwx /data/db /data/redis')
        docker('start', name)
        wait_ready(name)
        assert docker('exec', name, 'cat', '/data/django-secret') == secret
        docker('exec', name, '/yamtrack/.venv/bin/python', 'manage.py', 'shell', '-c', "from django.contrib.auth import get_user_model; U=get_user_model(); assert U.objects.filter(username='persistence_probe').exists(); assert not U.objects.filter(username='after_backup').exists()")
        docker('exec', name, 'redis-cli', 'ping')
        print('Startup, restart, cold restore, ownership repair and database rollback passed')
    except Exception:
        subprocess.run(['docker', 'logs', name], check=False)
        raise
    finally:
        subprocess.run(['docker', 'rm', '-f', name], check=False)
        subprocess.run(['docker', 'volume', 'rm', name], check=False)
        subprocess.run(['docker', 'volume', 'rm', name + '-backup'], check=False)
