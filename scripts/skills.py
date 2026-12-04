#!/usr/bin/env python3
"""List and install reviewed skill packs without replacing unrelated files."""

import argparse
import hashlib
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ".langspan-skills.json"
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def safe_name(value):
    if not isinstance(value, str) or not NAME.fullmatch(value) or len(value) > 64:
        raise ValueError(f"Invalid skill name: {value!r}")
    return value


def no_symlinks(path):
    """Check the spelling supplied by the caller before resolve hides links."""
    path = path.expanduser().absolute()
    for part in (*reversed(path.parents), path):
        if part.is_symlink():
            raise ValueError(f"Symlink in installation path; use the real path explicitly: {part}")
    return path


def files_in(directory):
    if directory.is_symlink() or not directory.is_dir():
        raise ValueError(f"Expected a real skill directory: {directory}")
    result = {}
    for path in sorted(directory.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"Symlinks are not installable resources: {path}")
        if path.is_file():
            result[path.relative_to(directory).as_posix()] = digest(path)
    if "SKILL.md" not in result:
        raise ValueError(f"Missing SKILL.md in {directory}")
    return result


def read_catalog(root=ROOT):
    data = json.loads((root / "catalog.json").read_text())
    names = [safe_name(s["name"]) for s in data["skills"]]
    if len(names) != len(set(names)):
        raise ValueError("Duplicate skills in catalog")
    for pack, selected in data["packs"].items():
        safe_name(pack)
        if not selected or len(selected) != len(set(selected)) or set(selected) - set(names):
            raise ValueError(f"Invalid pack: {pack}")
    return data


def selection(catalog, packs, names):
    known = {s["name"] for s in catalog["skills"]}
    selected = set()
    for pack in packs:
        if pack not in catalog["packs"]:
            raise ValueError(f"Unknown pack {pack!r}; use the list command")
        selected.update(catalog["packs"][pack])
    for name in names:
        safe_name(name)
        if name not in known:
            raise ValueError(f"Unknown skill: {name}")
        selected.add(name)
    if not selected:
        raise ValueError("Choose --pack or --skill explicitly")
    return sorted(selected)


def install(root, target, selected, update=False, dry_run=False):
    root = root.resolve()
    no_symlinks(root / "skills")
    target_spelling = no_symlinks(target)
    target = target_spelling.resolve()
    if target == root or root in target.parents:
        raise ValueError("Install into a consuming project's skill directory, outside this bundle")
    manifest_path = target / MANIFEST
    if manifest_path.is_symlink():
        raise ValueError("Installation manifest must not be a symlink")
    original_manifest = manifest_path.read_bytes() if manifest_path.exists() else None
    previous = json.loads(original_manifest) if original_manifest is not None else {"schema_version": 1, "skills": {}}
    if not isinstance(previous, dict):
        raise ValueError("Unrecognized installation manifest")
    if previous.get("schema_version") != 1 or not isinstance(previous.get("skills"), dict):
        raise ValueError("Unrecognized installation manifest")
    for name, entry in previous["skills"].items():
        safe_name(name)
        if not isinstance(entry, dict) or not isinstance(entry.get("files"), dict):
            raise ValueError(f"Invalid installation manifest entry: {name}")
    catalog = read_catalog(root)
    known = {s["name"] for s in catalog["skills"]}
    planned = []
    snapshots = {}
    next_manifest = json.loads(json.dumps(previous))
    selected = sorted({safe_name(name) for name in selected})
    if not selected:
        raise ValueError("Choose at least one skill explicitly")
    for name in selected:
        if name not in known:
            raise ValueError(f"Unknown skill: {name}")
        source = root / "skills" / name
        incoming = files_in(source)
        destination = target / name
        current = previous["skills"].get(name)
        snapshots[name] = None
        if destination.exists() or destination.is_symlink():
            if current is None:
                raise ValueError(f"Refusing to replace unmanaged skill: {destination}")
            actual = files_in(destination)
            snapshots[name] = actual
            if actual != current.get("files"):
                raise ValueError(f"Local edits detected; preserve and reconcile them first: {destination}")
            if actual == incoming:
                continue
            if not update:
                raise ValueError(f"Managed skill differs; use --update after reviewing the bundle: {name}")
        elif current is not None:
            raise ValueError(f"Managed skill is missing; reconcile the manifest first: {name}")
        next_manifest["skills"][name] = {"version": catalog["version"], "files": incoming}
        planned.append((name, source, destination))
    result = {"target": str(target), "changed": [x[0] for x in planned], "unchanged": sorted(set(selected) - {x[0] for x in planned}), "dry_run": dry_run}
    if dry_run or not planned:
        return result
    target.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".langspan-install-", dir=target.parent) as temp:
        stage = Path(temp)
        for name, source, _ in planned:
            shutil.copytree(source, stage / "new" / name, symlinks=True)
            if files_in(stage / "new" / name) != next_manifest["skills"][name]["files"]:
                raise ValueError(f"Source changed during installation: {name}")
        staged_manifest = stage / "manifest.json"
        staged_manifest.write_text(json.dumps(next_manifest, indent=2, sort_keys=True) + "\n")
        # Staging can take time. Recheck every selected destination and the
        # manifest before the first replacement, preserving intervening edits.
        no_symlinks(target_spelling)
        if manifest_path.is_symlink():
            raise ValueError("Installation manifest changed to a symlink")
        latest_manifest = manifest_path.read_bytes() if manifest_path.exists() else None
        if latest_manifest != original_manifest:
            raise ValueError("Installation manifest changed during staging; retry after reconciling it")
        for name, expected in snapshots.items():
            destination = target / name
            actual = files_in(destination) if destination.exists() or destination.is_symlink() else None
            if actual != expected:
                raise ValueError(f"Local edits detected during staging: {destination}")
        applied = []
        try:
            for name, _, destination in planned:
                backup = stage / "old" / name
                existed = destination.exists()
                if existed:
                    backup.parent.mkdir(exist_ok=True)
                    destination.rename(backup)
                applied.append((name, destination, backup, existed))
                (stage / "new" / name).rename(destination)
            staged_manifest.replace(manifest_path)
        except BaseException:
            for name, destination, backup, existed in reversed(applied):
                if destination.exists():
                    shutil.rmtree(destination)
                if existed:
                    backup.rename(destination)
            raise
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    show = sub.add_parser("list")
    show.add_argument("--pack")
    add = sub.add_parser("install")
    add.add_argument("--target", type=Path, required=True)
    add.add_argument("--pack", action="append", default=[])
    add.add_argument("--skill", action="append", default=[])
    add.add_argument("--update", action="store_true")
    add.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    try:
        catalog = read_catalog()
        if args.command == "list":
            if args.pack and args.pack not in catalog["packs"]:
                raise ValueError(f"Unknown pack: {args.pack}")
            chosen = set(catalog["packs"][args.pack]) if args.pack else None
            for skill in catalog["skills"]:
                if chosen is None or skill["name"] in chosen:
                    print(f"{skill['name']}: {skill['purpose']}")
            print("\nPacks: " + ", ".join(catalog["packs"]))
        else:
            names = selection(catalog, args.pack, args.skill)
            print(json.dumps(install(ROOT, args.target, names, args.update, args.dry_run), indent=2))
    except (ValueError, KeyError, OSError, json.JSONDecodeError) as exc:
        parser.exit(1, f"error: {exc}\n")


if __name__ == "__main__":
    main()
