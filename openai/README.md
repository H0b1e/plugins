# pstack for Codex and ChatGPT Desktop · 0.2.0

This community port of [pstack](../pstack) includes [60 skills](pstack/skills/) and [22 playbooks](pstack/skills/poteto-mode/playbooks/). The original Cursor and Claude Code integrations remain unchanged.

## Choose a Codex installation method

Both methods provide the same 60 skills and 22 playbooks. **Choose one.** Install standalone skills if you prefer short names. Choose the marketplace plugin if you want Codex to manage pstack as a single plugin or you already have skills with similar names.

| | [Standalone skills](#codex-standalone-skills-short-names) | [Marketplace plugin](#codex-marketplace-plugin-prefixed-names) |
|---|---|---|
| Download | Run the Python installer to fetch the ZIP, or supply a local ZIP for offline installation. | Codex fetches the GitHub repository, registers the marketplace and installs pstack from it. |
| Installation location | `~/.agents/skills/pstack-short/` | The Codex plugin cache |
| Skill syntax | `$name` | `$pstack:name` |
| First command | `$poteto-help` | `$pstack:poteto-help` |
| Updates | Rerun the installer with `--update`. | Refresh the marketplace and reinstall the plugin using the commands below. |

For example, to simplify the same error message, start a new Codex session and enter the line that matches your installation.

**Standalone skills**

```text
$bro Explain this error in plain English: connection refused.
```

**Marketplace plugin**

```text
$pstack:bro Explain this error in plain English: connection refused.
```

Both methods use `$` to invoke skills. Neither registers slash commands such as `/bro`.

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

Start a new session and try `$poteto-help`, `$reframe`, `$bro` or `$poteto-mode`.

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

Use the command in the column for your installation, followed by the example prompt.

| Standalone | Marketplace | Example prompt |
|---|---|---|
| `$in-your-own-words` | `$pstack:in-your-own-words` | Restate my request and list any assumptions that still need confirmation. |
| `$reframe` | `$pstack:reframe` | In simulation, the CPU stops making progress while the clock keeps ticking. Help me describe this precisely. |
| `$no-prose` | `$pstack:no-prose` | Review AGENTS.md and identify rules we could enforce with tests. |
| `$create-verification-skill` | `$pstack:create-verification-skill` | Create a repeatable acceptance test skill for this project. |
| `$maintain-verification-skill` | `$pstack:maintain-verification-skill` | Update the verification workflow to use the new startup command. |
| `$setup-pstack` | `$pstack:setup-pstack` | Show the available tools and help me choose a review depth for this session. |
| `$poteto-mode` | `$pstack:poteto-mode` | bug-fix Reproduce the failing test, fix the cause and rerun the test. |
| `$poteto-help` | `$pstack:poteto-help` | Which skill should I use to assess the risks of a change? |
| `$sharpen` | `$pstack:sharpen` | Rewrite this prompt with clear success criteria. |
| `$bro` | `$pstack:bro` | Explain this code in plain English. |
| `$correct` | `$pstack:correct` | Find the cause of this recurring mistake and add a check that catches it. |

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
