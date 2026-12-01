# Contributing

Keep this app close to upstream Yamtrack. Discuss new options and behavioral changes
in an issue before making a large contribution. Generic Yamtrack UI/application
improvements belong upstream in https://github.com/FuzzyGrim/Yamtrack whenever possible.

For packaging changes:

1. Make one focused branch and PR.
2. Preserve upstream attribution, license and the explicit base image pin.
3. Add meaningful tests for persistence or option-validation changes.
4. Run `python -m unittest discover -s tests -v` and `python scripts/validate.py`.
5. With Docker, run `docker build -t yamtrack-ha ./yamtrack` and `python scripts/smoke.py yamtrack-ha`.
6. Verify fresh install and cold backup/restore through Home Assistant OS on real hardware.
7. Update `yamtrack/CHANGELOG.md`; update the packaging version for user-facing releases.

Do not commit data directories, user-specific origins, accounts, API credentials,
calendar tokens or logs. Keep application support separate from packaging support.
