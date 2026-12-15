#!/usr/bin/env python3
"""Check the repository is a consistent Claude Code + Codex plugin.

Checks: manifests parse and agree on name and version, both marketplaces point
at an existing plugin directory, every skill has valid frontmatter, relative
links inside skills resolve, every skill named in the orchestrator exists, and
the generated agent files match their sources.
"""
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "mega-cooking"
errors = []


def err(msg):
    errors.append(msg)


def load_json(path):
    try:
        return json.loads(path.read_text())
    except Exception as exc:  # noqa: BLE001
        err(f"{path.relative_to(ROOT)}: {exc}")
        return {}


def frontmatter(path):
    text = path.read_text()
    if not text.startswith("---\n") or "\n---\n" not in text[4:]:
        err(f"{path.relative_to(ROOT)}: missing frontmatter")
        return {}, text
    front, body = text[4:].split("\n---\n", 1)
    meta = {}
    for line in front.splitlines():
        key, _, value = line.partition(":")
        meta[key.strip()] = value.strip()
    return meta, body


# Manifests
manifests = {
    "claude": load_json(PLUGIN / ".claude-plugin" / "plugin.json"),
    "portable": load_json(PLUGIN / "plugin.json"),
    "codex-legacy": load_json(PLUGIN / ".codex-plugin" / "plugin.json"),
}
for field in ("name", "version", "description"):
    values = {k: m.get(field) for k, m in manifests.items()}
    if len(set(values.values())) != 1 or None in values.values():
        err(f"manifests disagree on '{field}': {values}")

# Marketplaces
claude_market = load_json(ROOT / ".claude-plugin" / "marketplace.json")
codex_market = load_json(ROOT / ".agents" / "plugins" / "marketplace.json")
for label, market in (("claude", claude_market), ("codex", codex_market)):
    for entry in market.get("plugins", []):
        source = entry.get("source")
        path = source.get("path") if isinstance(source, dict) else source
        if not path or not path.startswith("./") or not (ROOT / path).is_dir():
            err(f"{label} marketplace: source '{path}' is not a directory starting with ./")
        if entry.get("name") != manifests["claude"].get("name"):
            err(f"{label} marketplace: entry name differs from the plugin name")

# Skills
skills = {}
for skill_md in sorted(PLUGIN.glob("skills/*/SKILL.md")):
    meta, body = frontmatter(skill_md)
    rel = skill_md.relative_to(ROOT)
    name = meta.get("name", "")
    skills[name] = body
    if name != skill_md.parent.name:
        err(f"{rel}: name '{name}' must match its directory")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        err(f"{rel}: name must be kebab-case")
    desc = meta.get("description", "")
    if not 40 <= len(desc) <= 1024:
        err(f"{rel}: description must be 40-1024 characters (is {len(desc)})")
    for link in re.findall(r"\]\(([^)#]+)\)", body):
        if "://" not in link and not (skill_md.parent / link).exists():
            err(f"{rel}: broken link '{link}'")

if "mega-cooking" not in skills:
    err("orchestrator skill 'mega-cooking' is missing")
else:
    for ref in set(re.findall(r"`(cooking-[a-z]+)`", skills["mega-cooking"])):
        if ref not in skills:
            err(f"orchestrator names skill '{ref}' which does not exist")
for name, body in skills.items():
    for ref in set(re.findall(r"`(cooking-[a-z]+)`", body)):
        if ref not in skills:
            err(f"skill '{name}' names skill '{ref}' which does not exist")

# Agents
for agent in sorted(PLUGIN.glob("agents/*.md")):
    meta, _ = frontmatter(agent)
    if meta.get("name") != agent.stem or not meta.get("description"):
        err(f"{agent.relative_to(ROOT)}: name must match the file and description is required")
for toml in sorted(PLUGIN.glob("codex-agents/*.toml")):
    try:
        data = tomllib.loads(toml.read_text())
        for key in ("name", "description", "developer_instructions"):
            if not data.get(key):
                err(f"{toml.relative_to(ROOT)}: missing '{key}'")
    except tomllib.TOMLDecodeError as exc:
        err(f"{toml.relative_to(ROOT)}: {exc}")

sync = subprocess.run(
    [sys.executable, str(ROOT / "scripts" / "build_agents.py"), "--check"],
    capture_output=True, text=True,
)
if sync.returncode != 0:
    err(sync.stdout.strip())

if errors:
    print("Validation failed:")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)
print(f"OK: {len(skills)} skills, {len(list(PLUGIN.glob('agents/*.md')))} Claude agents, "
      f"{len(list(PLUGIN.glob('codex-agents/*.toml')))} Codex agents, version {manifests['claude'].get('version')}")
