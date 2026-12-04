# 0002: Bad input is a ConfigError

Status: Approved
Date: 2026-12-04
Authors: Stephen Cox

## Context

Record 0001 left known gaps to close before 1.0.0
([#1](https://github.com/andronics/settings/issues/1)): input that made `resolve()` raise Python's own
exception, or silently give a wrong value. An application that catches `ConfigError` got a traceback.

## Decision

These raise `ConfigError`, with no text from the file in the message:

- a path with a NUL byte (`<PREFIX>CONFIG`, a `_FILE` variable, a `secret_file` leaf);
- YAML that can't be loaded: a value PyYAML can't construct, or nesting past the parser's reach;
- a section more than 100 mappings and lists deep;
- an int setting with more digits than Python converts.

Two more changes:

- An empty `<PREFIX>CONFIG` counts as unset, so the default path is used.
- A default that isn't a str, int or bool is a `ValueError` at declaration.

Not changed: unquoted YAML numbers and booleans still reach str, secret and list settings as YAML typed
them. The wiki says to quote them. A `${NAME:-default}` default stays literal text up to the first `}`,
as its tests pin, so a nested variable isn't expanded.

## Alternatives considered

- Catching `RecursionError` around `resolve()`: it would also swallow one from an application's own
  `check`, which record 0001 leaves uncaught.
- Rejecting non-string scalars for str settings: breaks files that resolve today.
- Supporting nested defaults, or refusing them: defaults are literal on purpose.

## Consequences

Each change turns a crash or a wrong value into an error, except the empty `<PREFIX>CONFIG`, which now
starts where it failed. A section deeper than 100 that resolved before is now refused. Wiki:
API-Reference, Security, Troubleshooting.

## Open questions

1. Is 100 the right depth limit? Recommended: yes; no real configuration comes near it.

## Change log

| Date | Change |
|---|---|
