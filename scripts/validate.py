#!/usr/bin/env python3
"""Validate the collection's packaging and source coverage, not its efficacy."""

import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

from skills import ROOT, files_in, read_catalog


LINK = re.compile(r"\[[^\]\n]+\]\(([^)\s]+)(?:\s+[^)]*)?\)")


def frontmatter(path):
    text = path.read_text()
    if not text.startswith("---\n") or "\n---\n" not in text[4:]:
        raise ValueError(f"Missing frontmatter: {path}")
    header, body = text[4:].split("\n---\n", 1)
    fields = {}
    for line in header.splitlines():
        if not line.strip():
            continue
        key, sep, value = line.partition(":")
        if not sep or key in fields or key not in ("name", "description"):
            raise ValueError(f"Use only one-line name and description fields: {path}")
        value = value.strip()
        if value.startswith('"'):
            value = json.loads(value)
        elif value.startswith("'") and value.endswith("'"):
            value = value[1:-1].replace("''", "'")
        elif ": " in value or " #" in value or value.startswith(("[", "{", "|", ">", "&", "*", "!")):
            raise ValueError(f"Quote ambiguous YAML scalars: {path}")
        fields[key] = value
    if set(fields) != {"name", "description"} or not all(isinstance(v, str) and v.strip() for v in fields.values()):
        raise ValueError(f"Required string fields absent: {path}")
    return fields, body


def check_links(path, boundary):
    errors = []
    text = re.sub(r"```.*?```", "", path.read_text(), flags=re.S)
    for match in LINK.finditer(text):
        url = match.group(1).strip("<>")
        split = urlsplit(url)
        if split.scheme or split.netloc or not split.path:
            continue
        destination = (path.parent / unquote(split.path)).resolve()
        if boundary != destination and boundary not in destination.parents:
            errors.append(f"Reference escapes package: {path}: {url}")
        elif not destination.exists():
            errors.append(f"Missing local reference: {path}: {url}")
    return errors


def agent_metadata(path, name):
    """Check this collection's quoted interface fields, not every host schema."""
    fields = {}
    in_interface = False
    seen_interface = False
    for line in path.read_text().splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if not line.startswith(" "):
            in_interface = line == "interface:"
            if in_interface:
                if seen_interface:
                    raise ValueError(f"Duplicate interface metadata: {path}")
                seen_interface = True
            continue
        if not in_interface:
            continue
        match = re.fullmatch(r"  ([a-z_]+): (.+)", line)
        if not match or match[1] in fields:
            raise ValueError(f"Use unique, quoted interface fields: {path}")
        try:
            value = json.loads(match[2])
        except ValueError as exc:
            raise ValueError(f"Use JSON-quoted interface strings: {path}") from exc
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"Empty or non-string interface field: {path}")
        fields[match[1]] = value
    required = {"display_name", "short_description", "default_prompt"}
    if not required <= fields.keys():
        raise ValueError(f"Missing interface fields: {path}")
    if not 25 <= len(fields["short_description"]) <= 64:
        raise ValueError(f"Short description must be 25-64 characters: {path}")
    selector = re.escape("$" + name) + r"(?![a-z0-9-])"
    if not re.search(selector, fields["default_prompt"]):
        raise ValueError(f"Default prompt must name the exact skill: {path}")
    return fields


def validate(root=ROOT):
    errors = []
    catalog = read_catalog(root)
    inventory = catalog["principle_inventory"]
    observed_ids = set(re.findall(r"^\| ((?:UX|SYS|VER|EXE|DES|REV|TUI|STO|PAR)-\d{3}) \|", (root / inventory["source"]).read_text(), re.M))
    if observed_ids != set(inventory["ids"]) or len(observed_ids) != inventory["count"]:
        errors.append("Preserved engineering principle inventory has drifted")
    names = {s["name"] for s in catalog["skills"]}
    actual = {p.name for p in (root / "skills").iterdir() if p.is_dir()}
    if names != actual:
        errors.append(f"Catalog/directory mismatch: {sorted(names ^ actual)}")
    for skill in catalog["skills"]:
        directory = root / "skills" / skill["name"]
        try:
            files_in(directory)
            fields, body = frontmatter(directory / "SKILL.md")
            agent_metadata(directory / "agents/openai.yaml", skill["name"])
            if fields["name"] != skill["name"]:
                errors.append(f"Wrong frontmatter name: {directory}")
            if len(fields["description"]) > 1024:
                errors.append(f"Description exceeds 1024 characters: {directory}")
            if len(body.splitlines()) > 500:
                errors.append(f"Move large guidance to references: {directory}")
            if "[TODO" in body or "LANGSPAN_SKILLS_ROOT" in body:
                errors.append(f"Incomplete or non-portable instructions: {directory}")
            for path in directory.rglob("*.md"):
                errors.extend(check_links(path, directory.resolve()))
        except (ValueError, OSError, KeyError) as exc:
            errors.append(str(exc))
    for path in root.rglob("*.json"):
        if ".git" not in path.parts:
            try:
                json.loads(path.read_text())
            except (ValueError, OSError) as exc:
                errors.append(f"Invalid JSON {path}: {exc}")
    for path in root.rglob("*.md"):
        if "skills" in path.relative_to(root).parts or "knowledge" in path.relative_to(root).parts:
            continue
        errors.extend(check_links(path, root.resolve()))
    sources = json.loads((root / "sources/transcripts.json").read_text())
    entries = sources["sources"]
    ids = [entry["video_id"] for entry in entries]
    if len(ids) != sources["source_count"] or len(ids) != len(set(ids)):
        errors.append("Transcript count or identity is inconsistent")
    for entry in entries:
        mapped = entry.get("skills", entry.get("candidate_skills", []))
        if not mapped or set(mapped) - names:
            errors.append(f"Invalid source-to-skill mapping for {entry['video_id']}: {mapped}")
        if not re.fullmatch(r"[a-f0-9]{64}", entry.get("sha256", "")):
            errors.append(f"Missing source hash: {entry['video_id']}")
        if entry.get("parent_source_id") and entry["parent_source_id"] not in {s["source_id"] for s in entries}:
            errors.append(f"Unresolved derivative source: {entry['video_id']}")
    if sum(bool(e.get("parent_source_id")) for e in entries) != sources["derivative_clip_count"]:
        errors.append("Derivative clip count is inconsistent")
    sync_path = root / "resources-sync.json"
    if sync_path.exists():
        sync = json.loads(sync_path.read_text())
        mappings = sync.get("copies", sync.get("mappings", sync))
        if isinstance(mappings, dict):
            mappings = [{"source": source, "targets": targets} for source, targets in mappings.items()]
        for mapping in mappings:
            source = root / mapping["source"]
            for destination in mapping["targets"]:
                try:
                    if source.read_bytes() != (root / destination).read_bytes():
                        errors.append(f"Bundled resource drift: {destination}")
                except OSError as exc:
                    errors.append(str(exc))
    if errors:
        raise ValueError("\n".join(errors))
    return {"skills": len(names), "packs": len(catalog["packs"]), "transcripts": len(entries), "preserved_principles": len(observed_ids), "result": "packaging-valid", "efficacy": "not-established-by-this-check"}


if __name__ == "__main__":
    try:
        print(json.dumps(validate(), indent=2))
    except (ValueError, KeyError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(1)
