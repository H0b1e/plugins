---
name: how
description: "Use for \"how does X work\", code walkthroughs before changing something, and placement / ownership / layering questions (\"where should this live\", \"which package owns this\", \"is this the right layer\"). Explains subsystem architecture, runtime flow, onboarding mental models. Use why for motivation."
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

# How

Explore the codebase to answer "how does X work?" questions.

If the scope is ambiguous, state your interpretation and explore. The user can redirect.

## 1. Explain

Spawn one Task subagent with `subagent_type: generalPurpose` and `readonly: true` that explores and explains in one pass. Give it the user's question and this brief:

> You are writing an architectural explanation for a senior engineer. Explore the codebase and write an explanation that a senior engineer unfamiliar with this area could read and walk away with a solid mental model. They should understand the architecture well enough to start working in it confidently. You have read-only access to the codebase.

## 2. Present

Present the subagent's output. Light edits for clarity or context from the conversation are fine. Do not substantially rewrite it.
