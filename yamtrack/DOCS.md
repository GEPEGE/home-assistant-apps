# Yamtrack (community): installation and operation

## Fresh install

1. Add `https://github.com/GEPEGE/home-assistant-apps` to the Home Assistant app store's repositories.
2. Install **Yamtrack (community)**. Wait for the local container build to finish.
3. In Configuration, set `timezone` to your IANA timezone (for example `Europe/Paris`).
4. Add every URL you will use to `origins`, including its scheme and port. For example:

   ```yaml
   timezone: Europe/Paris
   origins:
     - http://homeassistant.local:8100
     - http://192.168.1.50:8100
   registration: true
   ```

   Use **your own** Home Assistant address. Paths, credentials, wildcards and query strings are rejected.
5. Save, start the app, and open `http://homeassistant.local:8100` (or your configured IP).
6. Create an account and sign in. Afterwards, set `registration: false`, save and restart to close new account registration.
7. Once tested, enable **Start on boot** if desired. Initial boot is manual so you can configure origins first.

The initial version exposes upstream settings through three options only. It does
not expose API key customization, PostgreSQL, OIDC or ingress through its schema.

## Network and access

Only the web interface is published (container port 8000). Redis stays on loopback.
If you change the host port, update the URLs in `origins` to match, then restart.
An `Invalid HTTP_HOST` error usually means the accessed address is absent from origins.
A connection timeout instead calls for checking app state and connectivity.

Use a strong Yamtrack account password. Home Assistant login does not authenticate
users of this separate web interface. For remote access, use a private VPN or a
properly configured HTTPS reverse proxy with access controls. Installing this app
does not configure Cloudflare, publish DNS, or open router ports.

## Data, backups and restore

- `/data/db/`: upstream SQLite database directory.
- `/data/django-secret`: persistent Django signing secret, created once with mode 0600.
- `/data/redis/`: Redis append-only persistence.

The app requests **cold backups**: Home Assistant stops it while backing up data.
Create a backup from Home Assistant that includes this app, download a copy off-device,
and test restoring it to the same app identity. Uninstalling an app can delete its data.
A Yamtrack CSV export is useful for portability but is not a full app backup.

Updates under this repository's unchanged identity preserve `/data`. This app does
not offer an automated migration from a `local_yamtrack` app: the repository app has
a different identity and its own data. Keep the local installation until a separate,
verified migration is complete. A CSV import may transfer tracking data, but does not
transfer account credentials, full settings, or guarantee an identical history.

## Existing local enhanced packages

This public app is a separate **upstream-style** edition. It does not contain
custom episode pagination, scroll restoration, icon changes, Unwatched episodes,
all-day calendar exports or the custom CSV empty-search patch from local 0.1.x packages.
Installing it alongside your local package does not remove those local features.
The default port 8100 intentionally avoids local package port 8099.

## Updates and support

The base image is pinned to Yamtrack 0.26.3 and a digest. Upstream releases do not
silently update it. Redis is installed from Alpine at build time, so dependency
packages may change when rebuilding. Packaging and upstream version numbers differ.
Read the changelog and back up before updating. See the repository's maintenance guide.

During startup, migrations run before services are available. For failures, inspect
the app Log and the Supervisor build log. Redact personal data before opening an issue.
Do not disable protection mode or grant host privileges to troubleshoot this app.

## Restore verification

Version 0.1.1 repairs nested database and Redis ownership before startup, including
files restored with root ownership. It preserves file contents and the signing
secret. After updating from 0.1.0, verify that Redis starts and /health/ succeeds.
Then repeat a cold backup/restore test with a tracking change made after the backup.
A healthy Redis service alone does not prove that the correct database was restored.
