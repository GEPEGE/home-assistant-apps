# Changelog

## 0.1.0 (2026-12-01)

- Initial experimental public Home Assistant OS packaging of Yamtrack 0.26.3.
- Bundled Redis, persistent SQLite storage, persistent secret and cold backups.
- Validated origins, timezone and registration options.
- Database ownership adaptation for persistent storage.
- Default host port 8100 for parallel testing beside an existing local app.
- Automated adapter tests plus native amd64/aarch64 container build and smoke checks.
- No custom Yamtrack UI, importer or calendar modifications.
