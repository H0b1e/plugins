"""Install standalone pstack skills. Python 3.9+, no third-party packages."""
import argparse
import json
import re
import tempfile
import subprocess
from http.client import HTTPException
from io import BytesIO
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile

URL = "https://raw.githubusercontent.com/H0b1e/plugins/main/openai/pstack.zip"
MARK = ".pstack-standalone"

def download():
    try:
        with urlopen(URL, timeout=12) as response:
            return response.read()
    except (OSError, HTTPException) as error:
        print(f"ZIP download failed ({error}). Trying Git.")
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(["git", "clone", "--quiet", "--depth", "1", "--branch", "main",
                            "https://github.com/H0b1e/plugins.git", tmp], check=True, timeout=150)
            return (Path(tmp) / "openai/pstack.zip").read_bytes()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--zip", type=Path, help="Use a local pstack.zip instead of GitHub")
    parser.add_argument("--update", action="store_true", help="Back up and replace a managed install")
    args = parser.parse_args()
    base = Path.home() / ".agents"
    dest = base / "skills" / "pstack-short"
    if dest.is_symlink() or (dest.exists() and not (dest / MARK).is_file()):
        raise SystemExit(f"Refusing to replace unmanaged path: {dest}")
    if dest.exists() and not args.update:
        raise SystemExit(f"Already installed at {dest}. Use --update to back up and replace.")
    if args.zip:
        data = args.zip.read_bytes()
    else:
        data = download()
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=base) as temp, ZipFile(BytesIO(data)) as package:
        stage = Path(temp) / "new"
        meta = json.loads(package.read(".codex-plugin/plugin.json"))
        if meta["name"] != "pstack":
            raise SystemExit("Expected pstack.zip")
        names = set()
        for item in package.infolist():
            key = item.filename
            if not key.startswith(("skills/", "agents/")) and key != "LICENSE":
                continue
            if not re.fullmatch(r"[a-zA-Z0-9_./-]+", key) or ".." in key.split("/"):
                raise SystemExit(f"Invalid archive path: {key}")
            target = stage / key
            target.parent.mkdir(parents=True, exist_ok=True)
            content = package.read(item)
            if key.endswith(".md"):
                content = content.replace(b"$pstack:", b"$")
            if key.endswith("/SKILL.md"):
                name = target.parent.name
                if not re.fullmatch("[a-z0-9-]+", name) or f"name: {name}\n".encode() not in content:
                    raise SystemExit(f"Invalid skill: {key}")
                names.add(name)
            with target.open("xb") as stream:
                stream.write(content)
            if item.external_attr >> 16 & 0o111:
                target.chmod(0o755)
        if not {"reframe", "poteto-help", "poteto-mode", "in-your-own-words"} <= names:
            raise SystemExit("Incomplete pstack.zip")
        conflicts = [p for p in dest.parent.rglob("SKILL.md")
                     if dest not in p.parents and p.parent.name in names]
        if conflicts:
            raise SystemExit("Conflicting standalone skills: " + ", ".join(map(str, conflicts)))
        (stage / MARK).write_text(meta["version"], encoding="utf8")
        backup = None
        if dest.exists():
            backup = Path(tempfile.mkdtemp(prefix="pstack-backup-", dir=base)) / dest.name
            dest.rename(backup)
            print("Backup:", backup)
        try:
            stage.rename(dest)
        except OSError:
            if backup:
                backup.rename(dest)
            raise
        print(f"Installed {len(names)} standalone skills in {dest}. Start a new chat with $poteto-help.")

if __name__ == "__main__":
    main()
