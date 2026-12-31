"""Generate the OpenAI port from tracked upstream resources. Python 3.9+, Git."""
import argparse
import json
import re
import subprocess
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from io import BytesIO

root = Path(__file__).resolve().parent
plugin = root / "pstack"
upstream = root.parent / "pstack"
templates = root / "templates"
check = argparse.ArgumentParser()
check.add_argument("--check", action="store_true")
verify = check.parse_args().check

def read(path):
    return path.read_text(encoding="utf8")

def output(path, data):
    if verify:
        if not path.exists() or path.read_bytes() != data:
            raise SystemExit(f"Regenerate {path}")
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)

def header(text):
    _, meta, body = text.split("---", 2)
    name = re.search(r"^name: (.+)$", meta, re.M)[1]
    desc = re.search(r"^description: (.+(?:\n  .+)*)", meta, re.M)[1]
    if desc.startswith('"'):
        desc = json.loads(desc)
    elif desc.startswith(">-"):
        desc = " ".join(desc[2:].split())
    assert 0 < len(desc) <= 1024 and re.fullmatch("[a-z0-9-]{1,64}", name)
    return name, desc, body.strip()

skills = {}
for path in sorted((upstream / "skills").glob("*/SKILL.md")):
    name, desc, body = header(read(path))
    assert name == path.parent.name and name not in skills
    skills[name] = (desc, body)
books = sorted((upstream / "skills/poteto-mode/playbooks").glob("*.md"))
assert len(skills) >= 60 and len(books) >= 22

guide = """## Codex and ChatGPT execution rules

Apply these constraints throughout the workflow and linked materials.
Use the user's language. Resolve bundled skills relative to this skill's
parent directory. Interpret /name as a skill reference, Task and Project
as optional native delegation, AskQuestion as a chat question, and todo
tools as a checklist. Use skill-creator if available for authoring.
Use the current model and host defaults unless explicitly configured and
available. Use only authorized tools and project data. If delegation is
unavailable or not authorized, run separate sequential passes and disclose
shared context. Mark independent or blinded checks unavailable when necessary.
Do not invent results, access private host storage, or install dependencies
without authorization. In attachment-only chat provide proposed artifacts
and unrun checks. External actions, publication, cleanup and persistent
changes require appropriate user authorization even when a recipe assumes it.
"""
overrides = {
    "setup-pstack": "Configure pstack review depth, available models and task budgets when requested.",
    "poteto-help": "Explain available pstack skills, setup and workflows when asked for pstack help.",
    "poteto-mode": header(read(templates / "router.md"))[1],
}

def adapt(body):
    body = body.replace(".cursor/skills/", ".agents/skills/")
    body = body.replace("Cursor's built-in " + chr(96) + "create-skill" + chr(96), "skill-creator")
    body = body.replace("**create-skill** skill (Cursor's built-in for authoring SKILL.md files)", "**skill-creator** skill if available")
    body = re.sub(r"^3\. Pick the (?:worker model|runners) from .*",
                  "3. Use the host's current model by default. For a requested model comparison, enumerate available authorized choices and disclose missing arms.", body, flags=re.M)
    body = re.sub(r"^After all Phase B candidates complete, spawn .*",
                  "After Phase B, have a read-only judge score each anonymous candidate against the rubric and recommend a base. Report whether the judge was independent.", body, flags=re.M)
    body = re.sub(r" \(default .claude-[^)]+\)", "", body)
    body = re.sub(r".claude-opus-5-5-medium-fast.", "the inherited model", body)
    body = re.sub(r"Read each candidate's local transcript .*?unrelated projects\.",
                  "Use only authorized trial logs. Mark missing adherence evidence unknown.", body)
    body = body.replace("Cursor's " + chr(96) + "/loop" + chr(96) + " command", "a bounded retry loop")
    body = body.replace("Invoked at the end of every other playbook.", "Use only for requested PR work. Otherwise stop after local verification.")
    body = body.replace("Run `/deslop` from `cursor-team-kit` over the diff before commit.", "Review the diff for unnecessary changes before any requested commit.")
    return body

catalog = "\n".join(f"- [{n}](../{n}/SKILL.md) — {overrides.get(n, d)}"
                    for n, (d, _) in skills.items())
files = {}
for name, (desc, body) in skills.items():
    custom = templates / (name + ".md")
    if custom.exists():
        body = read(custom).replace("{catalog}", catalog)
    if name == "poteto-mode":
        principles = body.split("## Principles")[1].split("## Autonomy")[0]
        body = header(read(templates / "router.md"))[2]
        body += "\n\n## Detailed workflows\n\nFor help read ../poteto-help/SKILL.md. For configuration read ../setup-pstack/SKILL.md. For an explicit skill name read its sibling SKILL.md. Open the matching playbook before substantive work. Use worker.md for authorized workers.\n\n"
        body += "\n".join(f"- [{p.stem}](playbooks/{p.name})" for p in books)
        body += "\n\n## Principles\n" + principles
    if name == "reframe":
        body += "\n\nIf browsing is unavailable, use supplied sources or omit links and disclose that external examples could not be verified."
    if name == "automate-me":
        body = re.sub(r"### 1\..*?(?=### 2\.)", "### 1. Gather examples\n\nUse only supplied examples and authorized project history. Separate repeated preferences from one-off choices. If history is unavailable continue with the interview.\n\n", body, flags=re.S)
    if name == "show-me-your-work":
        body = re.sub(r"Read this run's transcript .*?unrelated private chats\.", "Compare the log to the current session's available evidence.", body)
    desc = overrides.get(name, desc).replace("Use for /" + name, "Use for $pstack:" + name)
    prefix = guide + "\n" if len(body) > 1200 or name in overrides or name in {"recall", "how", "architect"} else ""
    text = f"---\nname: {name}\ndescription: {json.dumps(desc, ensure_ascii=False)}\n---\n\n{prefix}{adapt(body).strip()}\n"
    assert header(text)[0] == name
    files[f"skills/{name}/SKILL.md"] = text.encode()

tracked = subprocess.check_output(["git", "ls-files", "-s", "--", "skills", "agents"], cwd=upstream, text=True)
executable = set()
for record in tracked.splitlines():
    info, key = record.split("\t")
    if key in files or "/test/" in key or ".test." in key or key.endswith("worktree-audit.sh"):
        continue
    if info.startswith("100755"):
        executable.add(key)
    source = upstream / key
    if key.startswith("skills/poteto-mode/") and (templates / source.name).exists():
        source = templates / source.name
    data = read(source)
    if key == "agents/poteto-agent.md":
        data = "# Delegated worker\n\nRead ../skills/poteto-mode/SKILL.md and ../skills/poteto-mode/worker.md in this plugin.\n"
    files[key] = (adapt(data) if key.endswith(".md") else data).encode()

manifest = ".codex-plugin/plugin.json"
for key in (manifest, "LICENSE"):
    files[key] = read(plugin / key).encode()
meta = json.loads(files[manifest])
market = json.loads(read(root.parent / ".agents/plugins/marketplace.json"))
entry = next(p for p in market["plugins"] if p["name"] == meta["name"])
assert (root.parent / entry["source"]["path"]).resolve() == plugin
assert (plugin / meta["skills"]).resolve() == plugin / "skills"
assert all(f"skills/poteto-mode/playbooks/{p.name}" in files for p in books)
for key, data in files.items():
    if key.endswith(".md"):
        assert b"agent-transcripts/" not in data, key
        for link in re.findall(r"\]\(([^)# ]+)", data.decode()):
            if ":" not in link:
                path = (plugin / key).parent / link
                target = path.resolve().relative_to(plugin).as_posix()
                assert target in files or any(f.startswith(target + "/") for f in files), (key, link)
archive = BytesIO()
with ZipFile(archive, "w") as z:
    for key, data in sorted(files.items()):
        if key not in (manifest, "LICENSE"):
            output(plugin / key, data)
        item = ZipInfo(key)
        item.create_system = 3
        item.external_attr = (0o100755 if key in executable else 0o100644) << 16
        z.writestr(item, data, compress_type=ZIP_DEFLATED)
extra = {p.relative_to(plugin).as_posix() for p in plugin.rglob("*") if p.is_file()} - files.keys()
if extra:
    raise SystemExit(f"Review stale or untracked plugin files: {extra}")
with ZipFile(archive) as z:
    assert {k: z.read(k) for k in z.namelist()} == files
dest = root / "pstack.zip"
if verify:
    # Different zlib versions can encode identical files differently.
    with ZipFile(dest) as z:
        if z.namelist() != sorted(files):
            raise SystemExit(f"Regenerate {dest}: unexpected archive entries")
        for item in z.infolist():
            key = item.filename
            mode = 0o100755 if key in executable else 0o100644
            if item.external_attr >> 16 != mode or z.read(item) != files[key]:
                raise SystemExit(f"Regenerate {dest}: mismatch in {key}")
else:
    output(dest, archive.getvalue())
print(meta["version"], len(skills), "skills,", len(books), "playbooks,", len(files), "files")
