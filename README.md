# GEPEGE Home Assistant Apps

Unofficial community apps for **Home Assistant OS**, maintained by [GEPEGE](https://github.com/GEPEGE).
These apps are installed through the Home Assistant app/add-on store, **not HACS**.

## Available apps

| App | Upstream software | Status |
| --- | --- | --- |
| [Yamtrack (community)](yamtrack/) | [FuzzyGrim/Yamtrack](https://github.com/FuzzyGrim/Yamtrack), pinned to 0.26.3 | Experimental; install and restore tested |

This repository is not affiliated with or endorsed by FuzzyGrim or the Home Assistant project.
Yamtrack itself is developed by FuzzyGrim and contributors. GEPEGE maintains this packaging.

## Install

[![Add repository to Home Assistant](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2FGEPEGE%2Fhome-assistant-apps)

Or open **Settings → Apps (Add-ons) → App store → ⋮ → Repositories** and add:

```text
https://github.com/GEPEGE/home-assistant-apps
```

Open **Yamtrack (community)**, read its [documentation](yamtrack/DOCS.md), then install.
The image is built on your device; the first install may take several minutes.
No external registry credentials are required.

**Initial testing:** this app uses port **8100** by default so it can coexist with
an existing local installation on 8099. It has its own empty data directory.
Do not uninstall an existing app or assume its data will be migrated.

## Scope

The public app packages the original Yamtrack application with Redis, persistent
SQLite storage and Home Assistant configuration. It does **not** include GEPEGE's
experimental UI changes, all-day calendar override, or custom import fixes.
Public app versions (starting at 0.1.0) are independent from earlier private/local
packages (0.1.3–0.1.6). They are different installation identities.

## Support and contributions

Report installation, options, persistence and packaging problems in
[this repository's issues](https://github.com/GEPEGE/home-assistant-apps/issues).
Do not post credentials, database exports, calendar tokens or personal logs publicly.
For Yamtrack application bugs, first reproduce them in an unmodified upstream
installation before reporting them to FuzzyGrim.

See [CONTRIBUTING.md](CONTRIBUTING.md) and [MAINTENANCE.md](MAINTENANCE.md).
A successful CI smoke test is not a substitute for testing install and restore
through the Home Assistant Supervisor on real hardware.

See [VALIDATION.md](VALIDATION.md) for automated checks and the completed Home Assistant OS backup/restore test of 0.1.1.\n\n## Credits, source and license

- Yamtrack: [FuzzyGrim and contributors](https://github.com/FuzzyGrim/Yamtrack).
- Support upstream: [FuzzyGrim on Ko-fi](https://ko-fi.com/fuzzygrim).
- Home Assistant packaging: GEPEGE.
- License: [GNU AGPL v3](LICENSE). See [NOTICE.md](yamtrack/NOTICE.md) for precise upstream provenance and modifications.
- Matching upstream application source: [Yamtrack 0.26.3](https://github.com/FuzzyGrim/Yamtrack/tree/76856f9e053e7f59469d1eac0238727263e2adfd), [source archive](https://github.com/FuzzyGrim/Yamtrack/archive/76856f9e053e7f59469d1eac0238727263e2adfd.tar.gz).
- Packaging source and build instructions: this repository and its version history. Third-party dependencies retain their respective licenses.
