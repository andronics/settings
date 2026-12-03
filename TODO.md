# TODO

Short-lived working list. Bugs and features with discussion belong in GitHub issues; this file is for what
the team (and its AI assistants) should know at a glance.

## Open

- [ ] Record 0002: close the NUL byte and deep YAML gaps, before 1.0.0 (design 0001)

## Decided against (don't re-propose without reading this first)

- Keeping settings in the original library: consumers take releases for modules they may not use (design 0001).
- Dropping sections for 1.0.0: breaks consumers that use them (design 0001).
- A `ConfigError` category per failure: no consumer handles them differently (design 0001).
- `secret` by name with `[tool.uv.sources]`: the built package would ask for PyPI's `secret` (design 0001).
- The name `process-settings`: a longer change for every consumer (design 0001).
- Fixing the known gaps inside the port: it would no longer be like for like (design 0001).
- Removing only one newline from file values: silently changes values read today (design 0001).

<!-- One line each: the idea, why not, and a link to the issue, PR or design record. For example:
- Helm chart: kustomize base + Flux overlays cover our clusters; a chart doubles the maintenance (design 0003).
-->
