# Attribution and source provenance

Yamtrack is developed by FuzzyGrim and contributors:
https://github.com/FuzzyGrim/Yamtrack

This Home Assistant app is unofficial community packaging maintained by GEPEGE.
It is not endorsed by FuzzyGrim or the Home Assistant project. Upstream names and
branding identify the software being packaged and do not imply endorsement.

## Pinned upstream

- Release: 0.26.3 (`v0.26.3`).
- Source commit: `76856f9e053e7f59469d1eac0238727263e2adfd`.
- Source: https://github.com/FuzzyGrim/Yamtrack/tree/76856f9e053e7f59469d1eac0238727263e2adfd
- Source archive: https://github.com/FuzzyGrim/Yamtrack/archive/76856f9e053e7f59469d1eac0238727263e2adfd.tar.gz
- Base image: `ghcr.io/fuzzygrim/yamtrack:0.26.3`.
- Multi-platform digest: `sha256:78497b454b2b52d3b1062f6fd238351d714cff0895db4369e49ace36f4622e75`.

The upstream application source and its legal notices are retained in the base image.
A verbatim copy of its GNU AGPL v3 license is included as LICENSE here and at the
repository root. Dependencies retain their original licensing terms.

## Packaging modifications (2026-12-01)

GEPEGE adds the Home Assistant manifest, configuration/storage bootstrap, bundled
loopback-only Redis, documentation and tests. The upstream entrypoint is renamed
and its database ownership operation is changed from `chown -R abc:abc db` to
`chown -R abc:abc /data/db`, so migrated SQLite files are writable through the persistent
symlink. The original migration and service startup sequence is preserved.
No Django views, providers or models are patched. Error-page support text is adjusted as documented below.

Packaging source is available under GNU AGPL v3 in:
https://github.com/GEPEGE/home-assistant-apps

Build with `docker build -t yamtrack-ha ./yamtrack` from this repository.
See `.github/workflows/validate.yaml` and `scripts/smoke.py` for executable
build/start/restart validation. No proprietary build tooling is required.

### Packaging changes in 0.1.1

Persistent SQLite and Redis trees have their ownership and modes repaired recursively on startup. Links and special files are rejected. The build-time patch_support_links.py modifies only the support paragraph in upstream templates/404.html and templates/500.html to direct initial reports to GEPEGE/home-assistant-apps and retain an upstream reference. No tracking logic is changed.
