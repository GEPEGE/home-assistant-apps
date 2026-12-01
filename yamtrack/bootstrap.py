"""HA options and persistent storage adapter."""
import json
import os
import secrets
import stat
from pathlib import Path
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo


def environment(options):
    timezone = options.get("timezone", "UTC")
    ZoneInfo(timezone)  # Reject unknown timezone before starting services.
    origins = options.get("origins", [])
    if not isinstance(origins, list) or not origins:
        raise ValueError("Configure at least one origin, e.g. http://homeassistant.local:8100")
    hosts = []
    clean_origins = []
    for value in origins:
        if not isinstance(value, str):
            raise ValueError("Each origin must be a URL string")
        url = urlsplit(value)
        if (url.scheme not in ("http", "https") or not url.hostname
                or url.username or url.password or url.path not in ("", "/")
                or url.query or url.fragment or "*" in value or "," in value
                or any(c.isspace() for c in value)):
            raise ValueError("Origins must be http(s)://host[:port], without paths or wildcards")
        _ = url.port  # Validate port.
        clean_origins.append(value.rstrip("/"))
        hosts.append(url.hostname)
    registration = options.get("registration", True)
    if not isinstance(registration, bool):
        raise ValueError("registration must be true or false")
    return {
        "TZ": timezone,
        "URLS": ",".join(clean_origins),
        "ALLOWED_HOSTS": ",".join(dict.fromkeys([*hosts, "localhost", "127.0.0.1"])),
        "REDIS_URL": "redis://127.0.0.1:6379/0",
        "REGISTRATION": str(registration),
        "DEBUG": "False",
        "PUID": "1000",
        "PGID": "1000",
    }


def persistent_secret(data):
    path = data / "django-secret"
    try:
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError:
        pass
    else:
        with os.fdopen(fd, "w") as file:
            file.write(secrets.token_urlsafe(64) + "\n")
    value = path.read_text().strip()
    if len(value) < 50:
        raise ValueError("Persistent secret is missing or invalid; do not overwrite it")
    path.chmod(0o600)
    return value


def database_link(app, data):
    target = data / "db"
    target.mkdir(parents=True, exist_ok=True)
    link = app / "db"
    if link.is_symlink():
        if link.resolve() != target.resolve():
            raise ValueError("Unexpected database symlink; refusing to replace it")
    elif link.exists():
        # Never silently discard or move an unexpected upstream database.
        if not link.is_dir() or any(link.iterdir()):
            raise ValueError("Image database directory is not empty; refusing to overwrite")
        link.rmdir()
        link.symlink_to(target, target_is_directory=True)
    else:
        link.symlink_to(target, target_is_directory=True)
    return target


def repair_storage_permissions(root):
    """Repair restored service data without following links outside this tree."""
    paths = [root]
    for directory, directories, files in os.walk(root, followlinks=False):
        paths.extend(Path(directory) / name for name in directories + files)
    # Validate the full tree before modifying anything. Service data needs only
    # regular files and directories, never links, sockets or device nodes.
    for path in paths:
        mode = path.lstat().st_mode
        if not (stat.S_ISDIR(mode) or stat.S_ISREG(mode)):
            raise ValueError(f"Unexpected special file in persistent storage: {path}")
    for path in paths:
        directory = path.is_dir()
        os.chown(path, 1000, 1000, follow_symlinks=False)
        path.chmod(0o750 if directory else 0o640)


def main():
    data = Path("/data")
    data.mkdir(parents=True, exist_ok=True)
    options = json.loads((data / "options.json").read_text())
    env = environment(options)
    env["SECRET"] = persistent_secret(data)
    db = database_link(Path("/yamtrack"), data)
    redis = data / "redis"
    redis.mkdir(exist_ok=True)
    # Upstream maps abc to 1000:1000 before launching supervisord.
    repair_storage_permissions(db)
    repair_storage_permissions(redis)
    # Traverse /data while keeping the secret file readable only by root.
    data.chmod(0o755)
    os.environ.update(env)
    print("Starting Yamtrack HA community app 0.1.1; data in /data; Redis on loopback", flush=True)
    os.execv("/upstream-entrypoint.sh", ["/upstream-entrypoint.sh"])


if __name__ == "__main__":
    main()
