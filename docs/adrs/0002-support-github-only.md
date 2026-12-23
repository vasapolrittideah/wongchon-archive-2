# ADR-0002: Support GitHub only

Status: Accepted

## Context

The process covers pull requests, merging, and CI, which work differently on each Git hosting service.

## Considered options

- **GitHub only:** one set of rules and templates to write and test.
- **Several hosts:** reaches more projects, but every rule needs a variant for each host.

## Decision

Support GitHub only.

## Consequences

- Standards can rely on GitHub features and terms directly.
- Projects on GitLab, Bitbucket, or other hosts cannot adopt Wongchon as it is.
