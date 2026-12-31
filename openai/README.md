# pstack for Codex and ChatGPT Desktop · 0.2.0

[原版 pstack](../pstack) 的社区移植版，提供 [60 个独立技能](pstack/skills/) 和 [22 个工作流](pstack/skills/poteto-mode/playbooks/)。安装一次即可按需选择。原版 Cursor 和 Claude Code 的入口保持不变。

## Codex

在安装了 Git 和支持 `codex plugin` 的 Codex CLI 的终端执行以下命令。桌面端和终端应使用同一个 Codex 配置目录。

```sh
codex plugin marketplace add H0b1e/plugins
codex plugin add pstack@hobie-plugins
```

已安装旧版的用户先执行 `codex plugin marketplace upgrade hobie-plugins`，再执行 `codex plugin add pstack@hobie-plugins`。若之前指定了旧分支，请在插件市场设置中改用主线。新建会话，输入 `$` 搜索技能。先试 `$pstack:poteto-help`。

| 入口 | 示例任务 |
|---|---|
| `$pstack:in-your-own-words` | 先复述我的需求，列出还没确认的假设。 |
| `$pstack:reframe` | 仿真时 CPU 不动了，时钟还在跳。帮我用专业术语描述现象。 |
| `$pstack:no-prose` | 审查 AGENTS.md，找出能用测试替代的规则。 |
| `$pstack:create-verification-skill` | 为当前项目编写可重复执行的验收技能。 |
| `$pstack:maintain-verification-skill` | 按新的启动方式更新已有验收流程。 |
| `$pstack:setup-pstack` | 查看可用能力，设置当前对话的审查深度。 |
| `$pstack:poteto-mode` | bug-fix 复现失败用例，修复后重跑。 |
| `$pstack:poteto-help` | 哪个技能适合评估改动风险？ |
| `$pstack:sharpen` | 改写这段提示词，明确成功条件。 |
| `$pstack:bro` | 用通俗语言解释这段代码。 |
| `$pstack:correct` | 找出重复出错的原因，补一个能拦住它的检查。 |

## ChatGPT Desktop

[下载 pstack.zip](./pstack.zip?raw=true)。如果工作区提供插件 ZIP 导入功能，在网页版 Plugins 中选择 Add ZIP file，安装后回到同一工作区，在新会话选择 pstack 并按名称调用，例如 `pstack reframe 帮我改写这段需求`。ZIP 需要手动更新。桌面端导入和技能展示尚未实测。

没有导入入口时，可从[技能目录](pstack/skills/)选择某一项，复制 SKILL.md 中第二条分隔线后的正文到项目指令或对话。按需要附上引用文件。粘贴正文只提供该项指令，不会安装其余技能或脚本。

## Compatibility

This community port exposes all 60 upstream skill names. Use the two Codex commands above, start a new session and select `$pstack:poteto-help`. For ChatGPT, import the ZIP where supported or paste a single skill body with its references. ChatGPT import has not been verified.

The router retains the short workflow index and links to detailed playbooks and principles. Setup records host-supported preferences. History uses authorized context. Worker briefs are reference material. Delegation, independent evaluation, browsing, background tasks and model selection depend on host capabilities. Cursor team-kit is not bundled. Some workflows require a local checkout, Bun, Bash, GitHub CLI or additional verification tools. The ZIP includes runtime sources, not preinstalled dependencies or upstream test fixtures.

## Development

Use Python 3.10+ and Git. Edit templates and build.py for host adaptations. Generated files under pstack/skills and pstack/agents are overwritten on rebuild. Commit generated output and ZIP together.

```sh
python openai/build.py
python openai/build.py --check
python openai/smoke.py
```

The smoke test installs the local marketplace under a temporary CODEX_HOME and compares Codex app-server discovery with the upstream directory list. Pass H0b1e/plugins as the argument to test the published main branch. No model inference is required.
