# ADR-0039: Require Wongchon's headings in an existing pull request template

Status: Accepted

## Context

`setup-project` asked whether a project wants to keep its own pull request template ([ADR-0033](0033-copy-the-scripts-into-each-project.md)). The check in CI accepts only the headings in `conventions/pull-requests.md`. In a trial, a pull request that followed the old template broke five rules, and nobody had warned about it.

## Considered options

- **Offer only to combine the two or to use Wongchon's, and say why:** every project has the same headings. The project has to change its template.
- **Let CI accept headings that the project lists:** more flexible, but needs a setting, and pull requests differ between projects.
- **Keep the old template, and turn off the check of the description:** nothing to change, but the project loses this part of the standard.

## Decision

`setup-project` offers to combine the templates or to use Wongchon's. When it combines them, the project's own parts become `###` headings under Wongchon's, which the check accepts.

The project owner chose the recommended option, based on the tradeoffs above. No other reasons were given.

## Consequences

- A template that already has the right `##` headings stays as it is, and the person is not asked about it.
- A person who agrees to neither has pull requests that fail the check until the template changes.
- Issue templates are not checked in CI, so a project can still keep its own.
