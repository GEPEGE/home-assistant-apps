# Maintenance and release checklist

## Before announcing the initial release

- Require green unit/config checks and container smoke tests on amd64 and aarch64.
- Test installation from this repository in Home Assistant OS on Raspberry Pi 5.
- Test account creation, closing registration, login and web origin validation.
- Test a tracked show, restart and cold backup/restore with disposable data.
- Confirm `/data` persists and no host privileges are needed.
- Keep the existing personal local installation until migration has been tested separately.
- Only then announce availability in the Home Assistant community forum.

## Upstream updates

Review upstream release notes and security fixes periodically. Select a specific
stable release, resolve its source commit and multi-platform container digest,
and update the Dockerfile and provenance together. Inspect upstream startup scripts
because the database-ownership guard intentionally fails on an unexpected change.
Check that upstream license and dependency notices are preserved.

Run all automated checks and Supervisor install/update/restore checks. Bump the
packaging version even when only the upstream image or dependencies change.
Document both versions. Do not silently use `latest` or enable automatic rebasing
of production data to new upstream versions.

## Build and source availability

The initial app builds locally from the Dockerfile; there is no GEPEGE binary image
release or package-publishing credential. The repository and exact linked upstream
source together document the code being built. Retain the matching source and notices
for any binary images distributed later, and make source easy to find next to those
images. If application code is modified later, label that edition, provide its
complete corresponding source and a prominent source link in its web interface.

The versioned base image is fixed, but Redis and Alpine package dependencies are
resolved by `apk` during each build. Treat rebuilds as potentially changed artifacts
and retain CI results. Updates and support remain a maintainer responsibility.

## Contacting upstream

Before opening an upstream issue/discussion, prepare a concise description, repository
link, exact upstream version, supported platforms and validation results. Ask whether
the maintainer would like a community-installation link in the documentation.
Do not imply they maintain or endorse this app. Submit generic application fixes as
separate source-level pull requests, not a bundle of build-time string-replacement patches.
