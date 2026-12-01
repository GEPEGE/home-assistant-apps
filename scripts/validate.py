"""Validate the repository manifest and its release invariants."""
from pathlib import Path
import re
import yaml

root = Path(__file__).resolve().parents[1]
config = yaml.safe_load((root / 'yamtrack/config.yaml').read_text())
repo = yaml.safe_load((root / 'repository.yaml').read_text())
assert repo['url'] == 'https://github.com/GEPEGE/home-assistant-apps'
assert set(config['arch']) == {'amd64', 'aarch64'}
assert config['ports']['8000/tcp'] == 8100
assert config['backup'] == 'cold'
assert config['options']['registration'] is True
assert not any(config.get(key) for key in ('privileged', 'host_network', 'docker_api', 'hassio_api', 'homeassistant_api'))
dockerfile = (root / 'yamtrack/Dockerfile').read_text()
assert re.search(r'^FROM ghcr.io/fuzzygrim/yamtrack:0\.26\.3@sha256:[a-f0-9]{64}$', dockerfile, re.M)
assert (root / 'LICENSE').read_bytes() == (root / 'yamtrack/LICENSE').read_bytes()
assert 'GNU AFFERO GENERAL PUBLIC LICENSE' in (root / 'LICENSE').read_text()
for path in ('README.md', 'yamtrack/DOCS.md', 'yamtrack/NOTICE.md', 'yamtrack/CHANGELOG.md'):
    assert (root / path).stat().st_size > 100
print('Repository validation passed')
