# Yamtrack for Home Assistant (unofficial)

[Yamtrack](https://github.com/FuzzyGrim/Yamtrack) is a self-hosted media tracker
created by FuzzyGrim and contributors. This app packages it for Home Assistant OS.

**Experimental:** initial public packaging; validate a fresh install and backup/restore
before moving real data. The app does not create Home Assistant entities and does
not require HACS.

- Upstream application: **0.26.3**, pinned by container digest.
- Public packaging version: **0.1.0**.
- Architectures: **aarch64** (including Raspberry Pi 5) and **amd64**.
- Redis included and bound to loopback; SQLite and secret persist in `/data`.
- Default web port: **8100**; direct web interface, without Supervisor ingress.
- No host network, Docker socket, host folders, Supervisor API or privileged mode requested.

Read [DOCS.md](DOCS.md) before installation and [NOTICE.md](NOTICE.md) for attribution.
