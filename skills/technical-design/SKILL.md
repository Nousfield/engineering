---
name: technical-design
description: Design or critique an implementation before coding. Use for component boundaries, state transitions, concurrent updates, migration, partial failure or recovery decisions.
---

# Design around the costly failure

Read the requested outcome, relevant project rules and current interfaces. Work from a plain request if there is no spec. Separate observed implementation, intended guarantees and design proposals. Preserve project language and conventions. Produce a design in the requested medium without implementing it.

If components disagree about the owner of durable state, surface that system decision before committing to an algorithm. If the promised outcome is unclear, isolate the product question. Otherwise reuse accepted boundaries.

Identify the smallest risk-bearing decision. For a routine change, describe the affected contract and a check. For a consequential decision, compare viable alternatives against the same constraints, explain the trade-off and recommend one. Introduce a component only if it owns a specific responsibility.

## For mutable or distributed state

- Name the invariant, state owner and authority used to resolve disagreement. Define the public result, error or uncertain outcome the caller can observe.
- Trace a successful operation from admission through delivery. Mark durable writes, the irreversible step and the point at which retry becomes unsafe. Distinguish a committed operation from a successfully delivered response.
- At each boundary that can change the outcome, interrupt the operation. Record the durable facts, client observation, permitted retry and recovery action. If the outcome is unknown, identify how to reconcile it before repeating an effect. Explain why running recovery twice is safe.
- For overlapping operations, show a concrete interleaving and where it is serialized or rejected. Identify resource ownership, ordering, timeouts and release on cancellation. For a migration, identify when old readers stop working and the last safe rollback point.

Example for a publish operation: a new revision is durable but its receipt is missing. Query the authoritative history by operation identity, including revisions followed by later writes. A missing receipt alone cannot justify an automatic retry.

Close with the smallest verification that could disprove the design at its riskiest boundary. State what operators can observe, which decisions block work and what another engineer should independently confirm. Give the test author an initial state, controllable interruption point and expected durable observation. For a design-only request, end there. Skip concerns that do not apply.
