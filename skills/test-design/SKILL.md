---
name: test-design
description: Design acceptance, regression and pre-implementation tests from requirements. Use to find false positives, choose test levels or write requested tests for retries, failures, permissions and concurrency.
---

# Make incorrect behavior observable

Derive the expected behavior from the user's goal and authoritative contracts before inspecting implementation details. Reuse the project's test framework, naming and language. If requirements conflict, surface the specific decision. A plan is sufficient unless the user requests executable tests.

For each critical property, name a plausible faulty implementation and the observation that distinguishes it from success. Select the cheapest level that exposes that difference. Test a pure rule in isolation, a persisted guarantee across the real storage boundary and a client-visible contract through its public interface.

Give a compact case for each distinct failure mode. Include requirement, controlled starting state, trigger, expected observation and the defect caught. Use synthetic data and an isolated fixture. Combine equivalent cases. Avoid checking private call order when public evidence is available.

## Choose cases by risk

- Boundaries: exercise the exact limit and one step beyond. For access changes, compare previously allowed, currently denied and unrelated users on fresh and repeated requests.
- Replays: submit one operation identity twice, then reuse it with a changed payload. Check receipts and count durable effects independently of responses. Obtain conflict semantics from the contract.
- Races: coordinate workers with an explicit barrier at a named boundary. Specify both schedules when their legal outcomes differ. Bound waiting and verify cleanup. Sleep alone cannot establish ordering.
- Recovery: test the last reversible step and first durable effect separately. Distinguish a raised exception from termination of an isolated child process. Reopen persisted state twice, check the original data and count effects. Keep live data out of the fixture.

When asked to write tests, first establish a failing baseline for the intended reason where possible. Missing dependencies are a blocked run. Avoid changing production code to make tests pass. Report commands, observations and remaining gaps separately from planned checks. If execution is unavailable, give a reproducible procedure and clearly label it unrun. Never claim independent verification for self-review.
