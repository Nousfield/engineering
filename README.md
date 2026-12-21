![Nousfield Engineering](docs/assets/nousfield-engineering.svg)

<h1 align="center">From idea to testable spec.</h1>

<p align="center">
  Nousfield Engineering is a set of practices for building software with AI agents.<br>
  Give the next engineer enough context to implement and verify a change without the original chat.
</p>

<p align="center">
  <a href="#a-restore-that-passes-the-wrong-test">Example</a> ·
  <a href="#four-planned-skills">Skills</a> ·
  <a href="#compatibility-probe">Compatibility</a> ·
  <a href="docs/README.md">Docs</a> ·
  <a href="LICENSE">MIT</a> ·
  <a href="README.ru.md">Русский</a>
</p>

> **MVP design** · The [compatibility probe](docs/specs/001-skill-contract/probe.md) is available for testing. The four product skills are still in design.

## A restore that passes the wrong test

> “Restore from backup. Accept the change if the archive unpacks successfully.”

An implementation could delete the live data before checking the archive. A valid backup would pass the test. A corrupt one could leave the user with nothing.

Here’s a handoff another engineer can verify independently.

| Step | Revised task |
| --- | --- |
| Goal | Restore a valid backup and keep the current data intact if validation fails. |
| Starting state | Save a known record in the live dataset. Prepare a backup with a different record and a corrupt copy of that backup. |
| Failure check | Try the corrupt copy. Expect an error. Restart the application and verify that the original record is unchanged. |
| Success check | Restore the valid backup. Restart and verify that the record from the backup is present. |

This example adapts [acceptance scenario E06](docs/acceptance.md). A typo in a help message only needs a quick local check. A restore operation needs explicit failure cases because it can destroy data.

## Four planned skills

Start with the question that matters for the change. Each skill is designed to work independently.

| Question | Skill | Expected result |
| --- | --- | --- |
| What does this project already require? | [`project-init`](docs/capabilities.md#project-init) | A map of local rules, checks and gaps. |
| What counts as done? | [`spec-design`](docs/capabilities.md#spec-design) | Scope, decisions, open questions and observable acceptance criteria. |
| What happens if the operation fails halfway? | [`technical-design`](docs/capabilities.md#technical-design) | State transitions, recovery rules and ownership of each decision. |
| Which defect would this check catch? | [`test-design`](docs/capabilities.md#test-design) | A test plan with inputs, actions and expected observations. |

## Compatibility probe

The [probe guide](docs/specs/001-skill-contract/probe.md) walks through a small test plugin in an isolated profile. The goal is to read marker A, upgrade to B, roll back to A and remove the skill without changing the test project.

The [distribution plan](docs/distribution.md) targets Agent Plugins 1.0 via Git for Codex, Claude Code and MiniMax Code, and a local skills directory for OpenCode. See the [Codex test notes](docs/specs/007-codex-plugin/README.md) for progress. Compatibility across all four clients remains unverified.

## Project guide

Nousfield Core is the first planned pilot. A second project with different tools will test portability. Engineering is designed to work without Core, a private Brain or an MCP server.

The design documents are currently in Russian.

- [Product scope](docs/product.md) · [Workflow](docs/workflow.md) · [Documentation map](docs/README.md)
- [Implementation plan](docs/specs/README.md) · [Acceptance scenarios](docs/acceptance.md) · [Evaluation](docs/evaluation.md)
- [Contributing](CONTRIBUTING.md) · [MIT license](LICENSE)
