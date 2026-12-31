# pstack for Codex and ChatGPT Desktop

Community port based on [Lauren Tan's pstack](../pstack). One skill routes to
condensed versions of the 22 playbooks plus how, why, blast-radius, architect,
tdd, swarm, arena, interrogate and reflect. No API keys or setup scripts.
Cursor model presets, slash commands, automated jobs and bundled verification
programs are not installed. Parallel execution depends on the host and permissions.

## Codex

Use a CLI with `codex plugin` support. Run on the machine and profile used by Codex.

```sh
codex plugin marketplace add H0b1e/plugins@feat/pstack-openai
codex plugin add pstack@hobie-plugins
```

Start a new session. Select poteto-mode from the skills menu or type
`$poteto-mode bug-fix Reproduce the failing test, fix it and rerun it.`
For local development use `codex plugin marketplace add .` from the repository root
instead of the GitHub command.

## ChatGPT Desktop

[Download pstack.zip](./pstack.zip?raw=true). On ChatGPT **web** open Plugins →
Add ZIP file, select this file, and install if prompted. On desktop use the same
account and workspace, open a new chat and select pstack via + or @.
If import is unavailable or rejected, paste the [skill](pstack/skills/poteto-mode/SKILL.md)
body starting at the heading into a project’s instructions or the current chat.
A ZIP import is a snapshot. [OpenAI permissions and updates](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt).

## 中文使用说明

Codex 用户运行上面的两条命令，打开新会话后选择 poteto-mode。
ChatGPT 用户下载上面的 ZIP，在网页版 Plugins → Add ZIP file 导入，
再回到桌面端同一工作区选择 pstack。没有导入权限或导入失败时，
可将上方技能文件从一级标题开始的内容粘贴到项目指令或当前对话。
导入副本需要手动更新。仅有附件时，请提供相关日志、源码或 diff。

- `pstack help` 查看模式
- `pstack trace-forensics 对齐两份仿真日志，找出首次分歧的周期和事务 ID。`
- `pstack blast-radius 只分析这份 diff 的兼容性和回归风险，不改代码。`
- `pstack interrogate 审查这个补丁，逐项给出证据和验证办法。`

## Maintainers

Run `python openai/build.py` from the repo root with Python 3.9+.
Commit the regenerated ZIP alongside source changes. Check the mode list against
upstream after syncing. Smoke test with a log-only prompt and confirm the response
does not claim local execution. Then test a failing case in a disposable checkout.
