# 0001: Scope: layered settings

Status: Approved
Date: 2026-12-03
Authors: Stephen Cox

## Context

Settings began as one of four modules in a library released under one version. It changed in 10 of
that library's 17 releases and in all four breaking ones, each released as a minor. Secrets moved out
first ([andronics/secret](https://github.com/andronics/secret)); settings is next. This module meets
charter-v1
([charter 0001](https://github.com/andronics/charter/blob/main/docs/design/0001-module-charter.md)).
1.0.0 waits until the original library has recorded its side of the split.

## Decision

- **One reason to change:** how a program's settings are declared, and resolved from a `_FILE`
  variable, an environment variable, a YAML file (or layers in its place) and the declared default.
- **Name and home:** distribution and import name `settings`, in the public repository
  `andronics/settings`. The code is in `settings/_settings.py`, which is private.
- **Owns:** `Setting`, `Settings` (declaration, `read_file`, `resolve`), `Layer`, `Resolved`, `Section`,
  `ConfigWarning`, `Value`, the checks `port`, `positive`, `non_negative`, `one_of`, and `ConfigError`.
  Aliases, `${VAR}` expansion, sections, list sections with fields and `secret_file` leaves,
  behaving as they did before the split; this repository's tests define that behaviour.
- **Sections are frozen at their v0.5.0 shape.** Nested records of an application's own objects are out
  of scope; no section feature is added.
- **Doesn't own:** how a secret is held or shown (secret); logging: warnings are returned on
  `Resolved.warnings` for the application to log; a project's own `config.py`; any network source.
- **Surface:** the twelve names above plus the template's `__version__` and `__description__`; snapshot
  in `charter-surface.json`.
- **Errors:** `ConfigError(Exception)`, exported, `category = "invalid"`, no subclasses. Messages never
  hold a secret setting's value, a secret leaf, or text expanded from a variable. `ValueError` from a
  declaration (`Settings(...)`, `one_of()`) and `TypeError` or `KeyError` from a typed accessor stay:
  programming errors, not configuration errors. A project's own `check` that raises something other than
  `ValueError` is not caught.
- **Setup functions:** `Settings.resolve` and `Settings.read_file`. Each takes its sources as
  parameters (`path`, `environ`), defaulting to `os.environ`; nothing else reads the environment or a
  file it wasn't handed.
- **File values:** a `_FILE` or `secret_file` value loses all trailing whitespace.
- **Dependencies:**
  - `secret`, for `Secret` and `MASK`: a secret setting's value is a `Secret`. Pinned at tag `v1.0.0`
    by git URL as a direct reference (PyPI's `secret` is an unrelated project). Settings sits above it;
    secret depends on nothing.
  - `PyYAML`, to read the config file and `_FILE` sections (`yaml.safe_load` only). The stdlib has no
    YAML parser, and every consumer's config file is YAML.
- **Versioning:** first release 1.0.0 (`Release-As: 1.0.0`). The API is the one it had before the split, except
  the import name and `ConfigError.category`.
- **Before 1.0.0:** the port leaves two known gaps, where `resolve()` lets an exception of Python's own
  escape: a NUL byte in a file path (`ValueError`) and deeply nested YAML (`RecursionError`). An issue
  tracks them, and record 0002 fixes them in their own PR.
- **Later:** claiming `config-v1` takes its own record after 1.0.0.

## Alternatives considered

- Keep settings in the original library: every consumer keeps taking releases for modules it may not
  use (Common Reuse Principle).
- Drop sections for 1.0.0: breaks consumers that use them, though only imports and the category should differ.
- A category per failure: no consumer handles them differently; changing one later is breaking.
- Depending on `secret` by name with `[tool.uv.sources]`: the built package then asks for PyPI's `secret`.
- Name `process-settings`: free on PyPI, but a longer change for every consumer.
- Fix the known gaps inside the port: the port would no longer be a like-for-like move.
- Remove one newline from file values, as secret's `read_secret_dir` does: silently changes values that
  consumers read today.

## Consequences

- Consumers change their imports to `settings` and `secret` and pin both by git URL, naming `secret`
  with the same URL and rev as settings does (uv refuses two spellings). A consumer that still needs
  other modules of the original library keeps it alongside.
- Code that catches `ConfigError` around `read_secret_dir` must catch secret's `SecretError` instead.
- `_FILE` and `secret_file` values lose all trailing whitespace; `read_secret_dir` removes one newline.
  One file can give two values by the two routes.
- PyPI can't host a package with a direct reference, and the name `settings` there isn't ours.
- Wiki: Introduction, Quick-Start, API-Reference, Security, Troubleshooting (each error), Testing-Guide,
  Architecture-Internals.

## Open questions

None. The name, owner, visibility, sections, error category, setup functions, `config-v1` timing, known
gaps, trailing whitespace and code layout were decided on 2026-12-03.

## Change log

| Date | Change |
|---|---|
| 2026-12-04 | Record 0002's fixes ship in the same PR as the port, not in one of their own. |
| 2026-12-04 | The port also fixes three cases, found in review, where an error message could hold a secret value or text expanded from a variable. Error text differs from before the split there, and for YAML syntax errors, which now give only the position. |
