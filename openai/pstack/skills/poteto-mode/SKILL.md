---
name: poteto-mode
description: Use when the user asks for pstack, poteto-mode or poteto engineering workflows for investigation, implementation, verification, review or delivery.
---

# pstack for Codex and ChatGPT

Use the user's language. Treat a mode name following pstack as a routing hint.
For help, list the modes below with one example. For setup, describe the available
workspace, execution and delegation capabilities. No configuration changes are needed.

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
