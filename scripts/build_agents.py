#!/usr/bin/env python3
"""Generate the Claude Code agents, Codex agents and the roles fallback
reference from the role sources in roles/.

Usage:
  python3 scripts/build_agents.py          write the generated files
  python3 scripts/build_agents.py --check  exit 1 if any generated file is stale
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "mega-cooking"
ORDER = ["scout", "diverger", "critic", "judge", "builder", "verifier"]
HEADER = "Generated from roles/{role}.md by scripts/build_agents.py. Edit the source, not this file."


def parse(path):
    text = path.read_text()
    if not text.startswith("---\n"):
        raise SystemExit(f"{path}: missing frontmatter")
    front, body = text[4:].split("\n---\n", 1)
    meta = {}
    for line in front.splitlines():
        key, _, value = line.partition(":")
        meta[key.strip()] = value.strip()
    for key in ("role", "description", "readonly"):
        if key not in meta:
            raise SystemExit(f"{path}: missing '{key}'")
    if "'''" in body:
        raise SystemExit(f"{path}: body must not contain ''' (breaks the TOML output)")
    return meta, body.strip() + "\n"


def claude_agent(meta, body):
    blocked = "Agent, Edit, Write, NotebookEdit" if meta["readonly"] == "true" else "Agent"
    return (
        "---\n"
        f"name: mc-{meta['role']}\n"
        f"description: {meta['description']}\n"
        f"disallowedTools: {blocked}\n"
        "model: inherit\n"
        "---\n\n"
        f"<!-- {HEADER.format(role=meta['role'])} -->\n\n"
        f"{body}"
    )


def codex_agent(meta, body):
    return (
        f"# {HEADER.format(role=meta['role'])}\n"
        f"name = \"mc_{meta['role']}\"\n"
        f"description = {json.dumps(meta['description'])}\n"
        f"developer_instructions = '''\n{body}'''\n"
    )


def roles_reference(roles):
    parts = [
        "# Role prompts\n",
        "<!-- Generated from roles/*.md by scripts/build_agents.py. Edit the sources, not this file. -->\n",
        "Use these when the packaged role agents are not available: paste the text "
        "for the role at the top of the brief you send to a general-purpose sub-agent.\n",
    ]
    for meta, body in roles:
        parts.append(f"## {meta['role'].capitalize()}\n")
        parts.append(body)
    return "\n".join(parts)


def main():
    check = "--check" in sys.argv
    roles = [parse(ROOT / "roles" / f"{r}.md") for r in ORDER]
    outputs = {PLUGIN / "skills" / "mega-cooking" / "references" / "roles.md": roles_reference(roles)}
    for meta, body in roles:
        outputs[PLUGIN / "agents" / f"mc-{meta['role']}.md"] = claude_agent(meta, body)
        outputs[PLUGIN / "codex-agents" / f"mc_{meta['role']}.toml"] = codex_agent(meta, body)

    stale = []
    for path, content in outputs.items():
        if check:
            if not path.exists() or path.read_text() != content:
                stale.append(str(path.relative_to(ROOT)))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
    if stale:
        print("Stale generated files (run scripts/build_agents.py):")
        print("\n".join(f"  {p}" for p in stale))
        return 1
    print(f"{'Checked' if check else 'Wrote'} {len(outputs)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
