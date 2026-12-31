"""Build the portable plugin using Python 3.9+ and the standard library."""
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

root = Path(__file__).resolve().parent
plugin = root / "pstack"
manifest = ".codex-plugin/plugin.json"
skill = "skills/poteto-mode/SKILL.md"
files = {name: (plugin / name).read_text(encoding="utf8").encode()
         for name in (manifest, skill, "LICENSE")}
meta = json.loads(files[manifest])
market = json.loads((root.parent / ".agents/plugins/marketplace.json").read_bytes())
entry = next(p for p in market["plugins"] if p["name"] == meta["name"])
assert (root.parent / entry["source"]["path"]).resolve() == plugin
assert (plugin / meta["skills"] / "poteto-mode/SKILL.md").resolve() == plugin / skill
body = files[skill].decode()
assert body.startswith("---\nname: poteto-mode\ndescription: ")
books = list((root.parent / "pstack/skills/poteto-mode/playbooks").glob("*.md"))
assert books and all(book.stem in body for book in books)
dest = root / "pstack.zip"
with ZipFile(dest, "w") as archive:
    for name, data in files.items():
        archive.writestr(ZipInfo(name), data, compress_type=ZIP_DEFLATED)
with ZipFile(dest) as archive:
    assert {k: archive.read(k) for k in archive.namelist()} == files
print(dest, meta["version"], len(books), "playbooks")
