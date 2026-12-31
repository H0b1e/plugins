---
name: recall
description: "Reconstruct your recent working context from your own chat history, live state, and the shared record (user reports, prior fixes, incidents), then hand back a tight current-state brief. Use for 'recall my work on X', 'catch me up', 'what have I been working on', 'where did I leave off', before starting or resuming work."
---

## Codex and ChatGPT execution rules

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

# Recover context

Scope to the current project and requested period (default seven days). Use
only conversation history exposed for this task, supplied handoffs and authorized
project records. For a particular thread use the session-pickup playbook.
For learning personal conventions use automate-me.

Establish branch and working tree state if accessible. Build a timeline of
decisions, rejected approaches, open questions, blockers and checks, citing
source and time. Compare with the current diff, test results and issue history.
Prefer live evidence for current state and flag disagreements. Deduplicate
repeated reports. Return a concise handoff with what changed, what remains,
the next check and any coverage gaps. Never claim access to unavailable chats.
