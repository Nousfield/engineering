---
name: project-init
description: Map an unfamiliar repository's development rules, sources of truth and verification commands, or integrate minimal agent guidance when requested. Use for onboarding or project setup reviews.
---

# Map the project before changing it

Start from the user's task and target directory. Work read-only for orientation, a setup proposal or a gap review. Apply setup edits only when requested. Use the project's language for artifacts and the user's language for discussion.

1. Identify the repository boundary and applicable instructions from the root to the target. In a monorepo, distinguish workspace commands from package commands. Follow links from the local guide before searching broadly. Avoid reading secrets, private datasets and generated trees.
2. Compare the relevant spec, build manifest, CI job, tests and implementation. Separate intended behavior from observed behavior. If they disagree, show the two locations and which decision or check is affected. Never silently replace a requirement with current behavior.
3. Return a short handoff: where to start, which rules apply, what to run (including working directory and prerequisites), and the most consequential gap. Label checks as documented, inferred or actually run with outcome. Run checks only within the requested scope. In an empty project, report what is unknown and propose the smallest next decision. Do not invent a stack or scaffold.
4. For requested setup, reuse the project's existing entry point. Link to authoritative pages instead of copying them. Preserve nested rules and unrelated edits. Do not install tools, enable hooks or change global configuration as a side effect of writing guidance.

Identify the earliest missing input for the requested outcome. A new idea may need a user-visible example. A mature service with a failing test can start at reproduction. Link to existing decisions and skip setup that already works. Stop at the map if the request was orientation only.

For a setup edit, verify each added link and compare the proposed result against the edited files a second time. The second pass should produce no diff. Report changed paths, unverified assumptions and any remaining conflict. A local onboarding request needs no separate report file.
