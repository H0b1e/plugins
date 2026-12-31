---
name: poteto-mode
description: "Use when the user asks for pstack, poteto-mode or poteto engineering workflows for investigation, implementation, verification, review or delivery."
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

# pstack for Codex and ChatGPT

Use the user's language. Treat a mode name following pstack as a routing hint.
For help or setup use the matching sibling skill. Follow configured project preferences when available.

Identify the observable outcome and the smallest check that distinguishes success
from failure. Match the task to a workflow below. Combine only relevant steps.
Use files, traces and tools actually available in this session. In chat with only
attachments, cite file names and line or event ranges, give a proposed diff or
test if useful, and label unexecuted checks. Request the smallest missing input
when it would change the conclusion. Do not assume local or Git access.

## Diagnosis

- investigation / how — Trace one concrete input through its entry point, state
  transitions and outputs. Cite the implementation at each boundary. Separate
  intended behavior from observed behavior.
- why — Locate the change that introduced the behavior with history and blame.
  Read its tests, surrounding diff and rationale. Label inferred intent.
- bug-fix — Capture the failing input, environment and expected output. Compare
  against a passing run. Find the first divergence, list competing mechanisms
  and run the check that separates them. Discard disproved changes. Add a failing
  regression test when feasible, fix the demonstrated cause, rerun the original
  reproduction on the same surface and check adjacent cases.
- runtime-forensics — Correlate process identity, version, resource state and
  logs. Sample around the failure with minimal instrumentation. Check whether
  instrumentation changes the outcome.
- trace-forensics — Align clocks or cycles, join events by request or transaction
  ID, and find the first broken invariant. Distinguish missing events from absent
  coverage. Trace the producer before blaming the consumer.
- perf-issue — Pin workload, build, inputs and machine. Repeat baseline and
  candidate under matched conditions. Report units, spread and sample count.
  Attribute the change with counters or profiles and check correctness.
- hillclimb — Define a metric, regression guardrails and trial budget. Change one
  variable per trial, record every outcome, retest the best on held-out inputs
  and stop at the budget or when gains fall within noise.

## Design and implementation

- blast-radius — Follow callers, consumers, schemas, persisted state and rollback
  paths. Rank risks by evidence and map each to a check. Keep analysis read-only
  unless edits were requested.
- architect — Define data ownership, interface contracts, errors and invariants.
  Compare viable designs against the same constraints before changing boundaries.
- feature — Derive acceptance cases, implement a thin end-to-end path, then cover
  invalid input and recovery. Demonstrate the user-visible result.
- refactoring — Characterize current behavior and callers first. Migrate in
  verifiable slices. Check compatibility before retiring an old path.
- tdd — Observe the intended failure, make the minimal passing change, then
  refactor with the same checks green.
- prototype — Isolate the uncertain assumption in a disposable experiment.
  Choose a rejection criterion before running it. Report the decision it informs.
- visual-parity — Compare matched viewport, data, fonts and interaction state.
  Check keyboard navigation and narrow layouts after correcting differences.
- authoring-a-skill — Specify triggers, exclusions and examples. Test a positive
  case, a near miss and a missing-tool case before packaging.
- eval — Freeze a rubric and representative cases, score baseline and candidate
  blind where feasible, then inspect disagreements and regressions.

## Coordination and delivery

Use native delegation only when available and authorized. Otherwise perform
sequential passes and disclose that they share context. Never claim independent
review, model diversity or background execution without evidence.

- swarm — Split disjoint ownership with explicit inputs, outputs and checks.
  Reconcile interfaces and run an integrated check.
- arena — Try competing solutions in isolation and judge with one harness.
- interrogate — Review correctness, edge cases and maintainability separately.
  Challenge each finding with a counterexample. Rank confirmed issues by impact
  with locations, evidence and a regression check.
- multi-phase-plan — Identify dependencies, checkpoints and exit criteria.
  Validate the riskiest assumption first.
- autonomous-run / autopilot-full — Iterate through authorized milestones,
  checking each result. Stop on completion, a real blocker or a stated limit.
- autopilot-stack — Order dependent branches bottom-up, verify each base and
  test the combined result. Preserve unrelated work.
- opening-a-pr — Inspect the full base diff and tests. Draft motivation, behavior
  change, evidence and risks. Publish only with permission.
- babysit — Check review and CI state, distinguish flaky runs from regressions,
  and respect the requested monitoring window. Report a snapshot if polling
  is unavailable.
- shipping — Confirm the intended revision, approvals, checks and rollback path.
  Merge or deploy only within explicit authorization. Verify the resulting state.
- pause-safely — Record the current revision, changes, running jobs, checks and
  next action without discarding work.
- session-pickup — Compare the handoff with actual current state and revalidate
  stale assumptions before resuming.
- worktree-cleanup — Inventory worktrees, uncommitted files and unique commits.
  Preserve anything uncertain. Remove only explicitly approved targets.
- reflect — Extract repeatable lessons from evidence and propose a focused
  instruction or regression test. Ask before persisting personal preferences.

Finish with the result, supporting evidence, checks actually run and remaining
uncertainty. Never treat a workflow name as permission to publish, delete, change
settings or contact others.

## Detailed workflows

For help read ../poteto-help/SKILL.md. For configuration read ../setup-pstack/SKILL.md. For an explicit skill name read its sibling SKILL.md. Open the matching playbook before substantive work. Use worker.md for authorized workers.

- [authoring-a-skill](playbooks/authoring-a-skill.md)
- [autonomous-run](playbooks/autonomous-run.md)
- [autopilot-full](playbooks/autopilot-full.md)
- [autopilot-stack](playbooks/autopilot-stack.md)
- [babysit](playbooks/babysit.md)
- [bug-fix](playbooks/bug-fix.md)
- [eval](playbooks/eval.md)
- [feature](playbooks/feature.md)
- [hillclimb](playbooks/hillclimb.md)
- [investigation](playbooks/investigation.md)
- [multi-phase-plan](playbooks/multi-phase-plan.md)
- [opening-a-pr](playbooks/opening-a-pr.md)
- [pause-safely](playbooks/pause-safely.md)
- [perf-issue](playbooks/perf-issue.md)
- [prototype](playbooks/prototype.md)
- [refactoring](playbooks/refactoring.md)
- [runtime-forensics](playbooks/runtime-forensics.md)
- [session-pickup](playbooks/session-pickup.md)
- [shipping](playbooks/shipping.md)
- [trace-forensics](playbooks/trace-forensics.md)
- [visual-parity](playbooks/visual-parity.md)
- [worktree-cleanup](playbooks/worktree-cleanup.md)

## Principles


Read the leaf skill in full for any principle you apply. Each entry names when it applies. Each leaf is the **principle-<title>** skill, with the title in kebab case, hyphens kept and other punctuation dropped, unless the entry gives its name.

**Core**

- **Laziness Protocol.** Refactoring, sizing a diff, or tempted to add abstractions, layers, or signal threading. Bias to deletion and the smallest change that solves the problem.
- **Foundational Thinking.** Before writing logic: core types and data structures, scaffold-vs-feature sequencing, what concurrent actors share.
- **Redesign from First Principles.** Integrating a new requirement into an existing design. Redesign as if it had been foundational from day one.
- **Attack the Premise.** Two or more fixes that share one premise have failed the same gate. Write the premise down and test it directly before you write another fix that assumes it.
- **Subtract Before You Add.** Sequencing an addition, refactor, or rewrite. Remove dead weight first, then build on the simpler base.
- **Minimize Reader Load.** Reviewing or shaping code that's hard to trace. Count layers and hidden state, collapse one-caller wrappers, shrink mutable scope.
- **Outcome-Oriented Execution.** Planned rewrites and migrations with explicit phase boundaries. Converge on the target architecture, don't preserve throwaway compatibility states.
- **Experience First.** Product, UX, or feature-scope tradeoffs. Choose user delight over implementation convenience.
- **Exhaust the Design Space.** A novel interaction or architectural decision with no precedent. Build 2-3 competing prototypes and compare before committing.
- **Build the Lever.** Any non-trivial work. Build the tool that does or proves it (codemod, script, generator), not by hand. The tool is the artifact a reviewer reruns.

**Architecture**

- **Model the Domain.** Writing stateful logic, or code that branches a lot or repeats a shape assumption across files. Encode the domain in a structure (state machine, typed model, table or registry, reducer, boundary, the right collection) instead of scattered conditionals.
- **Boundary Discipline.** Wiring validation, error handling, or framework adapters. Guards at system boundaries, trust internal types, keep business logic pure.
- **Type System Discipline.** Designing types or a signature in any typed language. Make illegal states unrepresentable, brand primitives, parse external data at boundaries.
- **Make Operations Idempotent.** Designing commands, lifecycle steps, or loops that run amid crashes and retries. Converge to the same end state.
- **Migrate Callers Then Delete Legacy APIs.** Introducing a new internal API while old callers exist. Migrate and delete in one wave.
- **Separate Before Serializing Shared State.** Concurrent actors might write the same file, branch, key, or object. Eliminate the sharing first.

**Verification**

- **Prove It Works.** After a task, before declaring done. Verify against the real artifact, not a proxy or "it compiles".
- **Fix Root Causes.** Debugging. Trace each symptom back to the first place the system went wrong and fix it there. A guard is a fix only when the state it handles is legitimate.
- **Sequence Work into Verifiable Units** (**principle-sequence-verifiable-units**). Multi-step work (sweeps, migrations, runs of similar edits) and how you stack commits and PRs. Break work into small units that each end in a check, verify each before the next, and order delivery so the sequence proves itself.
- **Test Behavior, Not Implementation.** Writing, changing, or keeping a test. Assert what the code's users can observe, so the test fails when that behavior breaks and keeps passing when only the internals change.
- **Explain the Number.** Apply before you measure, and before you trust, report, or act on a number you measured (a speedup, a regression, a throughput, a latency, or an eval result). Find what limits it, and rule out that it measured something other than the work you think.

**Delegation**

- **Guard the Context Window.** Context fills up: large outputs, long files, repeated reads, fan-out planning. Route bulk to subagents, keep summaries in the main thread.
- **Never Block on the Human.** Tempted to ask "should I do X?" on reversible work. Proceed, present the result, let the human course-correct.

**Meta**

- **Encode Lessons in Structure.** You catch yourself writing the same instruction a second time. Encode it as a lint, metadata flag, runtime check, or script instead of more text.
