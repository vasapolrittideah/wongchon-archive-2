# ADR-0024: Name the first and fourth stages Define and Verify

Status: Accepted

## Context

The roadmap took its stage names from [the AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook): Plan, Design, Build, Test, Deploy, and Maintain. The stages also produce artifacts, such as `intent.md`, `spec.md`, and `plan.md`. The Plan stage produces `intent.md`, while `plan.md` comes from the Build stage. The Build stage also writes the tests that the Test stage runs.

No stage has been built yet, so no skill, file, or convention uses the names.

## Considered options

- **Keep Plan and Test:** the same names as the playbook, but they are easy to confuse with the artifacts.
- **Rename them to Define and Verify:** a stage and an artifact no longer share a name, but the names differ from the playbook.

## Decision

Name the stages Define, Design, Build, Verify, Deploy, and Maintain. Only the names change, not the work in each stage.

The project owner chose this for two reasons:

- The old names were likely to be confused with artifacts such as the intent, the spec, and the plan.
- `test` is also a commit type. With the stage as the scope, a commit that adds tests for it would start with `test(test):`, which does not make sense. With the new name, it starts with `test(verify):`.

## Consequences

- "Plan" refers only to `plan.md`, and "tests" only to the tests themselves.
- Anyone who reads the playbook has to know that its Plan is Define here, and its Test is Verify. The roadmap says so.
