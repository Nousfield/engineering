"""Build a disposable, deterministic Git fixture outside the product tree."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from urllib.request import urlopen

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
URL = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
DIGEST = "0a4aad95ce337878ad38802ebf0daa3fde76abe3f65400c86bcbb1ec0b3ab883"
NAME = "nousfield-probe"
SKILL = Path("skills/read-marker")
RESOURCE = SKILL / "references/marker.txt"
INSTRUCTION = """---
name: read-marker
description: Read the installed compatibility marker when asked to check this probe.
---

Read [the marker](references/marker.txt) relative to this skill directory.
Return only its trimmed contents. If unavailable, report "unavailable".
Do not infer the value from previous messages or modify any files.
"""


def schema_validator(source):
    if source:
        data = source.read_bytes()
    else:
        with urlopen(URL, timeout=15) as response:
            data = response.read()
    if hashlib.sha256(data).hexdigest() != DIGEST:
        raise ValueError("Unexpected schema digest. Review upstream changes first.")
    schema = json.loads(data)
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema)


def validate(root, validator):
    validator.validate(json.loads((root / "plugin.json").read_text()))
    names = set()
    for path in sorted(root.glob("skills/*/SKILL.md")):
        _, header, body = path.read_text().split("---", 2)
        name = yaml.safe_load(header)["name"]
        if name in names:
            raise ValueError("duplicate skill name")
        names.add(name)
        if path.parent.name != name:
            raise ValueError("skill directory mismatch")
        links = re.findall(r"\]\(([^)]+)\)", body)
        for link in links:
            target = (path.parent / link).resolve()
            if not target.is_relative_to(path.parent.resolve()):
                raise ValueError("reference outside skill")
            if not target.is_file():
                raise ValueError("missing resource")
        if links != ["references/marker.txt"]:
            raise ValueError("unexpected probe reference")
    if names != {SKILL.name}:
        raise ValueError("expected exactly one probe")


def check_failures(root, validator):
    for error in ("duplicate skill name", "missing resource", "reference outside skill"):
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp) / "fixture"
            shutil.copytree(root, copy)
            if error == "duplicate skill name":
                shutil.copytree(copy / SKILL, copy / "skills/z-copy")
            elif error == "missing resource":
                (copy / RESOURCE).unlink()
            else:
                (copy / SKILL / "SKILL.md").write_text(
                    INSTRUCTION.replace("references/marker.txt", "../../LICENSE")
                )
            try:
                validate(copy, validator)
            except ValueError as exc:
                if str(exc) != error:
                    raise
                print("Rejected:", error)
            else:
                raise RuntimeError("Failed to reject " + error)


def git(root, *args):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
    for role in ("AUTHOR", "COMMITTER"):
        env[f"GIT_{role}_NAME"] = "Nousfield Probe"
        env[f"GIT_{role}_EMAIL"] = "probe@example.invalid"
        env[f"GIT_{role}_DATE"] = "2026-12-20T00:00:00Z"
    return subprocess.check_output(["git", *args], cwd=root, env=env, text=True).strip()


def build(root, validator):
    if root == ROOT or ROOT in root.parents:
        raise ValueError("Choose a new directory outside Engineering")
    root.mkdir()
    (root / RESOURCE.parent).mkdir(parents=True)
    manifest = {"$schema": URL, "name": NAME, "description": "Read a compatibility marker."}
    (root / "plugin.json").write_text(json.dumps(manifest, indent=2) + "\n")
    catalog = root / ".agents/plugins/marketplace.json"
    catalog.parent.mkdir(parents=True)
    entry = {
        "name": NAME,
        "source": {"source": "local", "path": "./"},
        "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
        "category": "Productivity",
    }
    catalog.write_text(json.dumps({"name": "nf-test", "plugins": [entry]}, indent=2) + "\n")
    shutil.copyfile(ROOT / "LICENSE", root / "LICENSE")
    (root / SKILL / "SKILL.md").write_text(INSTRUCTION)
    for marker in ("A", "B"):
        (root / RESOURCE).write_text(marker + "\n")
        validate(root, validator)
        if marker == "A":
            check_failures(root, validator)
            git(root, "init", "-b", "main", "--object-format=sha1")
        git(root, "add", ".")
        git(root, "commit", "-m", "Record probe marker " + marker)
        git(root, "tag", "probe-" + marker.lower())
        print(marker, git(root, "rev-parse", "HEAD"))
    if git(root, "diff", "--name-only", "probe-a", "probe-b") != RESOURCE.as_posix():
        raise RuntimeError("Unexpected revision difference")
    print(root.as_uri())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--schema", type=Path, help="Local copy of the pinned schema")
    args = parser.parse_args()
    build(args.directory.resolve(), schema_validator(args.schema))
