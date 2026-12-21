---
name: architecture-design
description: Decide system boundaries, interfaces, ownership and technology trade-offs for a new product or cross-component change. Use when a choice affects multiple consumers or is costly to reverse.
---

# Decide only what constrains downstream work

Read the user-visible promise, existing boundaries and operational constraints. Preserve the project's language. If two plausible user outcomes imply different designs, surface the unresolved product choice first. A local implementation detail rarely needs an architecture decision.

Trace a representative request or data change across components. Identify who owns the authoritative state, which consumers depend on it, where trust changes and what callers can rely on during partial failure. For a new product, start from the simplest deployable shape that could meet those constraints.

Compare credible options, including keeping the current arrangement when feasible. Apply the same decision-driving constraints to each. Consider compatibility, failure isolation, operational cost and reversibility only where material. Distinguish measurements from estimates. When the decision hinges on an unknown, propose the smallest experiment and state which result would change the recommendation.

State the choice or recommendation, decisive trade-off, affected interface, migration boundary and reason to reconsider. Preserve explicit user choices. Do not present a recommendation as approved. Record a durable decision in an existing location only when appropriate and authorized.

Hand off the agreed interface and owner before parallel consumers begin. Identify what can proceed independently and the integration observation that would falsify the design. Leave internal algorithms and failure transitions to component design unless they determine the system choice.
