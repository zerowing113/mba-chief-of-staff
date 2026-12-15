"""Install a private Kellogg workspace or preview and apply a managed update."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile

SOURCE = Path(__file__).resolve().parent
STATE = ".mba-install.json"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def files(folder):
    result = {}
    for item in sorted(folder.rglob("*")):
        if item.is_symlink():
            raise ValueError("Unexpected source link")
        if item.is_file() and item.suffix in {".md", ".py"}:
            result[item.relative_to(folder).as_posix()] = item.read_bytes()
    return result


def payload(source):
    kit = files(source / "kit")
    managed = {"Assistant/" + name: data for name, data in kit.items()}
    for name in ("AGENTS.md", "CLAUDE.md"):
        managed[name] = kit["PLAYBOOK.md"]
    managed["START-HERE.md"] = kit["START-HERE.md"]
    for engine in (".agents", ".claude"):
        managed[engine + "/skills/mba/SKILL.md"] = kit["skills/mba/SKILL.md"]
    managed["Assistant/VERSION"] = (source / "VERSION").read_bytes()
    return managed


def safe(root, name):
    path = root / name
    if Path(name).is_absolute() or ".." in Path(name).parts:
        raise ValueError("Invalid file path")
    if path.resolve() != path or any(p.is_symlink() for p in [path, *path.parents]):
        raise ValueError("Linked destination refused: " + name)
    return path


def atomic(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as handle:
        temp = Path(handle.name)
        handle.write(data)
    try:
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def install(destination, apply=False, source=SOURCE):
    root = Path(destination).expanduser().resolve()
    source = source.resolve()
    if root == source or source in root.parents or root in source.parents:
        raise ValueError("Keep source and private workspace separate")
    if any((p / ".git").exists() for p in (root, *root.parents)):
        raise ValueError("Choose a private folder outside Git")
    state = safe(root, STATE)
    existing = state.is_file()
    if not existing and root.exists() and any(root.iterdir()):
        raise ValueError("Choose an empty destination, or follow the file-only update guide")
    old = json.loads(state.read_bytes()) if existing else {}
    if existing and old.get("product") != "mba-chief-of-staff":
        raise ValueError("Unrecognized workspace")
    previous = old.get("managed", {})
    version = (source / "VERSION").read_text().strip()
    new = payload(source)
    hashes = {name: digest(data) for name, data in new.items()}
    changes = {}
    conflicts = []
    originals = {}
    retired = sorted(set(previous) - set(new))
    for name, data in new.items():
        path = safe(root, name)
        current = path.read_bytes() if path.exists() else None
        if current == data:
            continue
        if current is not None and digest(current) != previous.get(name):
            conflicts.append(name)
        elif current is None and name in previous:
            conflicts.append(name)
        else:
            changes[name] = data
            originals[name] = current
    if conflicts:
        raise ValueError("Preserved local edits or deletions. Resolve before updating: " + ", ".join(conflicts))
    if existing and not apply:
        print("Preview", old["version"], "->", version)
        print("Files to change:", ", ".join(changes) or "none")
        print("Retired files retained for review:", ", ".join(retired) or "none")
        return
    if apply and not existing:
        raise ValueError("Update requires an installed workspace")
    if existing and tuple(map(int, version.split("."))) < tuple(map(int, old["version"].split("."))):
        raise ValueError("Refusing a downgrade")
    if not existing:
        for name, data in files(source / "starter").items():
            if name in changes:
                raise ValueError("Starter conflicts with kit")
            changes[name] = data
            originals[name] = None
        changes[".gitignore"] = b"*\n"
        originals[".gitignore"] = None
    written = []
    try:
        for name, data in changes.items():
            path = safe(root, name)
            if (path.read_bytes() if path.exists() else None) != originals[name]:
                raise ValueError("File changed during setup: " + name)
            atomic(path, data)
            written.append(name)
        for name, expected in hashes.items():
            if digest(safe(root, name).read_bytes()) != expected:
                raise ValueError("Verification failed: " + name)
        atomic(state, json.dumps(dict(product="mba-chief-of-staff", version=version,
                                       managed=hashes), indent=2).encode())
    except Exception:
        for name in reversed(written):
            if originals[name] is None:
                safe(root, name).unlink()
            else:
                atomic(safe(root, name), originals[name])
        raise
    print("Verified", version, "in", root)
    if retired:
        print("Retired files retained for review:", ", ".join(retired))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination")
    parser.add_argument("--apply", action="store_true", help="Apply an update to an existing workspace")
    args = parser.parse_args()
    try:
        install(args.destination, args.apply)
    except (OSError, ValueError, KeyError) as exc:
        parser.error(str(exc))
