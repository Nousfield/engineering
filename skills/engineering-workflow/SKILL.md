---
name: engineering-workflow
description: Choose and carry out a proportionate engineering workflow for multi-stage requests, from a product idea through implementation, independent review, integration and delivery. Use to resume work or decide what must happen next.
---

# Route work by the missing outcome

Identify the requested endpoint first. A question about readiness ends in a judgment. A design request ends in a design. A request to implement includes relevant checks. Shipping externally requires authorization. Use project terminology, language and existing artifacts. Do not require a chat transcript, particular tool or folder layout.

Enter at the first missing decision or missing evidence needed for that endpoint. Reuse adequate work. The names below refer to optional skills. Apply their underlying decisions directly when they are unavailable. Avoid loading unrelated skills.

- An unfamiliar project may need a narrow map of rules and checks (project-init). A new idea needs a user, observable benefit, boundary and example first (product-design).
- Compare system choices only when a constraint, shared contract or costly commitment is at stake (architecture-design). Turn agreed behavior into bounded work and distinguishing criteria (spec-design).
- Resolve risky mechanics such as failure boundaries and ownership (technical-design). Define observations that would expose a plausible defect (test-design).
- For a bug, start with a reproducer. For a refactor, capture behavior to preserve. For research, identify the decision and run the smallest discriminating experiment. For review, examine evidence against the contract without silently editing the subject.

Scale effort by consequence. For an easily reversed local edit, make the requested change and check it directly. For bounded behavior, keep scope, examples and evidence together in one existing place. For access, data loss, irreversible effects or uncertain recovery, state the invariant and require independent evidence before calling the result accepted. A one-line change can be critical.

## When carrying work through delivery

1. Before critical implementation, turn a counterexample into an executable check in the existing harness when feasible. Establish failure for the intended reason. A missing dependency proves nothing about the defect. If execution is blocked, preserve the setup, expected result and gap. Continue independent work.
2. Implement the smallest coherent change. Run the targeted check, then related regressions. Keep the original acceptance condition unless evidence changes the requirement. A failure in the requirement goes back to its owner.
3. For independent review, give another authorized reviewer the requirement, revision and reproduction steps. Do not spawn agents or send material without authority. If alone, self-check and mark independent review pending. Address findings and retest affected claims.
4. Verify interacting changes together on the actual candidate. If that revision changes, reassess affected results. When integration is outside scope, state exactly what remains unverified.
5. Compare observations with the requested outcomes. Separate passed, partial, failed and untested work. Keep critical acceptance open for missing evidence. Before authorized delivery check the target, version, recovery plan and post-delivery signal. Report actual delivery separately.

At a handoff, give only what the next person needs: result, evidence tied to a revision or input, remaining uncertainty and next decision. Avoid creating reports or gates for their own sake.
