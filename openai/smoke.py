"""Exercise marketplace installation and Codex discovery in a fresh profile."""
import json
import os
import sys
from pathlib import Path
import shutil
import subprocess
import tempfile

repo = Path(__file__).resolve().parents[1]
standalone = sys.argv[1:] == ["--standalone"]
expected = {("" if standalone else "pstack:") + p.parent.name for p in (repo / "pstack/skills").glob("*/SKILL.md")}
codex = shutil.which("codex.cmd" if os.name == "nt" else "codex")
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as home:
    env = dict(os.environ, CODEX_HOME=home)
    def run(*args):
        subprocess.run([codex, *args], env=env, check=True, cwd=home, timeout=90)
    if standalone:
        env.update(HOME=home, USERPROFILE=home)
        subprocess.run([sys.executable, str(repo / "openai/install.py"), "--zip",
                        str(repo / "openai/pstack.zip")], env=env, check=True)
    else:
        run("plugin", "marketplace", "add", sys.argv[1] if len(sys.argv) > 1 else str(repo))
        run("plugin", "add", "pstack@hobie-plugins")
    proc = subprocess.Popen([codex, "app-server"], env=env, cwd=home,
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            text=True, encoding="utf8")
    def send(method, params, ident=None):
        request = dict(method=method, params=params)
        if ident is not None:
            request["id"] = ident
        proc.stdin.write(json.dumps(request) + "\n")
        proc.stdin.flush()
        if ident is not None:
            for line in proc.stdout:
                reply = json.loads(line)
                if reply.get("id") == ident:
                    if "error" in reply:
                        raise RuntimeError(reply["error"])
                    return reply["result"]
            raise RuntimeError("No server response")
    try:
        send("initialize", {"clientInfo":{"name":"pstack_test","version":"1"}}, 1)
        send("initialized", {})
        group = send("skills/list", {"cwds":[home],"forceReload":True}, 2)["data"][0]
        names = {s["name"] for s in group["skills"] if s.get("enabled", True)
                 and ("pstack-short" if standalone else "hobie-plugins") in s["path"]}
        print("Discovered", len(names), "errors", group.get("errors", []))
        assert names == expected, (expected - names, names - expected)
    finally:
        proc.stdin.close()
        proc.wait(timeout=15)
