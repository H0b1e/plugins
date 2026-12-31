# pstack for Codex and ChatGPT Desktop · 0.2.0

This community port of [pstack](../pstack) includes [60 skills](pstack/skills/) and [22 playbooks](pstack/skills/poteto-mode/playbooks/). The original Cursor and Claude Code integrations remain unchanged.

## Codex standalone skills (short names)

Requires Python 3.9 or later. Run the commands below in an empty directory, or [download install.py](./install.py?raw=true) and run it directly. The installer downloads the ZIP from the main branch and falls back to Git if the download fails. No marketplace setup is required.

**Linux / macOS**

```sh
curl -fsSLo install-pstack.py https://raw.githubusercontent.com/H0b1e/plugins/main/openai/install.py && python3 install-pstack.py
```

**Windows PowerShell**

```powershell
Invoke-WebRequest https://raw.githubusercontent.com/H0b1e/plugins/main/openai/install.py -OutFile install-pstack.py -ErrorAction Stop
py install-pstack.py
```

Start a new session and try `$poteto-help`, `$reframe`, `$bro` or `$poteto-mode`. Omit `pstack:` from any example in the table below. Short names use a dollar sign. The installer does not register slash commands.

- **Offline installation** — Download [pstack.zip](./pstack.zip?raw=true) and run `python3 install-pstack.py --zip pstack.zip`. On Windows, use `py` in place of `python3`.
- **Update** — Run `python3 install-pstack.py --update`. The installer backs up the previous version under `~/.agents/pstack-backup-*/`. Merge any local edits manually.
- **Uninstall** — Move `~/.agents/skills/pstack-short/` outside the skills directory. The installer stops if it finds a conflicting standalone skill directory.
- **Marketplace plugins** — The installer leaves existing plugins unchanged. If you see both short and prefixed names, disable the marketplace plugin in Codex to keep only the short names.

## Codex marketplace plugin (prefixed names)

Requires Git and a Codex CLI version that supports `codex plugin`. If you use Codex Desktop, make sure it shares the same Codex configuration directory as your terminal.

```sh
codex plugin marketplace add H0b1e/plugins
codex plugin add pstack@hobie-plugins
```

To update, run `codex plugin marketplace upgrade hobie-plugins` followed by `codex plugin add pstack@hobie-plugins`. If you previously pinned an older branch, switch to `main` in the marketplace settings first. Start a new session and type `$` to browse skills. Try `$pstack:poteto-help` first.

## Examples

| Skill | Example prompt |
|---|---|
| `$pstack:in-your-own-words` | Restate my request and list any assumptions that still need confirmation. |
| `$pstack:reframe` | In simulation, the CPU stops making progress while the clock keeps ticking. Help me describe this precisely. |
| `$pstack:no-prose` | Review AGENTS.md and identify rules we could enforce with tests. |
| `$pstack:create-verification-skill` | Create a repeatable acceptance test skill for this project. |
| `$pstack:maintain-verification-skill` | Update the verification workflow to use the new startup command. |
| `$pstack:setup-pstack` | Show the available tools and help me choose a review depth for this session. |
| `$pstack:poteto-mode` | bug-fix Reproduce the failing test, fix the cause and rerun the test. |
| `$pstack:poteto-help` | Which skill should I use to assess the risks of a change? |
| `$pstack:sharpen` | Rewrite this prompt with clear success criteria. |
| `$pstack:bro` | Explain this code in plain English. |
| `$pstack:correct` | Find the cause of this recurring mistake and add a check that catches it. |

## ChatGPT Desktop

[Download pstack.zip](./pstack.zip?raw=true). If your workspace supports ZIP imports, select **Add ZIP file** under **Plugins** in ChatGPT on the web. Open the same workspace in the desktop app, start a new chat and select pstack. Try `pstack reframe Rewrite this requirement using precise technical terms.` Import a fresh ZIP to update. Desktop import and skill discovery have not been verified.

If ZIP import is unavailable, choose a [skill](pstack/skills/) and paste the body of its `SKILL.md` after the second `---` line into your project instructions or chat. Attach any referenced files you need. This provides instructions for one skill without installing scripts or other skills.

## Compatibility

The router retains the short workflow index and links to detailed playbooks and principles. Setup records host-supported preferences. History uses authorized context. Worker briefs are reference material. Delegation, independent evaluation, browsing, background tasks and model selection depend on host capabilities. Cursor team-kit is not bundled. Some workflows require a local checkout, Bun, Bash, GitHub CLI or additional verification tools. The ZIP includes runtime sources, not preinstalled dependencies or upstream test fixtures.

## Development

Use Python 3.10+ and Git. Edit templates and build.py for host adaptations. Generated files under pstack/skills and pstack/agents are overwritten on rebuild. Commit generated output and ZIP together.

```sh
python openai/build.py
python openai/build.py --check
python openai/smoke.py
python openai/smoke.py --standalone
```

The smoke test installs the local marketplace under a temporary CODEX_HOME and compares Codex app-server discovery with the upstream directory list. Pass H0b1e/plugins as the argument to test the published main branch. No model inference is required.
