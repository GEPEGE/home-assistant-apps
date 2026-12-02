# Validation record

## Yamtrack app 0.1.1

This is an experimental community package. The following checks are recorded, not a guarantee of compatibility with every Home Assistant installation.

### Automated checks

Passed on native AMD64 and AArch64 runners:
- Manifest and repository checks; eight bootstrap unit tests.
- Docker build and application startup.
- Redis connectivity and HTTP health endpoint.
- Database and signing-secret persistence across restart.
- Cold snapshot and restore with deliberately incorrect nested storage ownership.
- Database rollback: a user created after the snapshot is absent after restoration; the earlier user and signing secret remain.

[CI run for 0.1.1](https://github.com/GEPEGE/home-assistant-apps/actions/runs/46714850218).

### Home Assistant OS test

Reported by the maintainer on 2026-12-02, using the Home Assistant Supervisor:
- Fresh installation from this repository.
- Account creation, adding a TV show and recording watched episodes.
- Account and watched progress preserved after restart.
- Registration disabled through app options.
- After updating to 0.1.1, healthy operation with successful background tasks.
- Backup and restore of this app: episodes marked watched after backup returned to unwatched after restoration.

The initial 0.1.0 restore test exposed Redis storage permissions that prevented startup. Version 0.1.1 repairs nested permissions; its restore test subsequently passed.

### Remaining coverage

No claim is made for all Home Assistant OS/Supervisor versions, every storage backend, power-loss recovery, large libraries, upgrades from future upstream versions, or migration from private local packages. Automated ARM64 coverage is not a substitute for testing every ARM device.
