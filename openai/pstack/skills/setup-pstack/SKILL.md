---
name: setup-pstack
description: "Configure pstack review depth, available models and task budgets when requested."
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

# Configure pstack

Inventory actual session capabilities for files, execution, reviews and delegation.
Report unknowns. Use the current model and host defaults unless the user selects
an available alternative. Do not infer model entitlements from a product name.

Ask for missing preferences together. Offer a lean profile (one pass plus
targeted checks), balanced (implementation plus review), or thorough (alternative
designs and independent review where available). Map coding, investigation,
review and routine tasks to requested models only if the host exposes them.
Record fallback, time or trial budget, and review depth. Explain which settings
are advisory and which the host actually applied.

Default to the current conversation. For requested project persistence, propose
a scoped pstack section in AGENTS.md, preserving existing instructions and
updating the same section on repeat runs. In chat without write access provide
a ready-to-paste project instruction. Never edit the host's global model settings.
