---
name: spec-design
description: Turn a feature request or discussion into a testable specification, review acceptance criteria for loopholes, or split a change into independently implementable tasks with dependencies.
---

# Define a verifiable change

Read the closest instructions, task format, canonical behavior and relevant tests. Reuse established terminology, identifiers and artifact language. In review mode, return findings and targeted replacement criteria. Edit files only when requested. Planning does not start implementation or delegation.

## Choose depth by consequence

- S: local and easily reversed, no meaningful contract change. State the change and a local check in one or two sentences.
- M: changed observable behavior with bounded effects. Capture goal, exclusions, decisions and acceptance examples in one compact task.
- L: credible data loss, changed access, duplicate external effects or difficult recovery. Even a one-line change can qualify. Add invariants, failure boundaries, evidence needed before implementation and an independent verification plan.

Use the highest relevant consequence. If evidence is missing, identify the specific uncertainty. Look up answers in project material first. Ask only for decisions that affect scope or correctness. Continue with independent parts and label reversible assumptions.

## Check the starting point

If the user-visible rule is ambiguous, show two concrete outcomes and isolate the decision before specifying dependent work. If a shared interface is unsettled, identify its owner and consumers. Leave independent work actionable. Existing decisions need only a reference. A low-risk task may skip both steps.

## Write or challenge the task

Identify the actor, desired outcome and what must remain unchanged. Link decisions to their sources. Distinguish accepted decisions, proposals and blockers. Preserve the user's intent without inventing infrastructure or objectives.

For each important requirement, give the initial state, action and observable outcome. Name the evidence that can confirm it. Imagine a plausible broken solution that still passes each criterion. Add the smallest observation that rules it out. For example, successful unpacking says nothing about the fate of existing data on a damaged restore. Check the original record after failure and restart.

For parallel work, give each task one deliverable, owned paths or interfaces, prerequisites and a check. Put a shared contract before its consumers and joint verification after them. Verify the graph has no cycles and no simultaneous owners of the same edit. Identify independent work explicitly.

Finish with a handoff check. Could someone without this chat identify what to implement, what to preserve, which decisions remain open and how to falsify success? Remove empty sections. For critical work, hand off a concrete counterexample for a pre-code check, plus the unresolved mechanism for technical design. Distinguish ready to implement from accepted. Do not mark unrun criteria as passed.
