# Architecture Internals

How settings works inside: for contributors, reviewers and AI assistants. User-facing behaviour belongs on the other pages.

## Overview

One module. `Settings` validates the declarations once; `resolve()` then reads the sources and
returns a `Resolved`. Nothing is cached or global.

## Components

| Module | Responsibility |
|---|---|
| `settings/__init__.py` | The public names and the version |
| `settings/_settings.py` | Declarations, resolution, sections, expansion and checks (private) |

A new module gets its own row.

## Data flow

1. `read_file()` parses the config file into a `Layer`, unless `layers` were passed.
2. For each setting, the first level that has it wins: `_FILE`, variable, each layer, default.
3. The value is expanded (if the layer says so), coerced, compared across aliases, checked, and wrapped
   in `Secret` if secret. Sections are shape-checked and frozen instead.
4. Unknown keys and variables, and aliases in use, become warnings. The first invalid value raises
   `ConfigError`; there is no partial result and no retry.

## Design decisions

Why things are the way they are is recorded in [docs/design/](https://github.com/andronics/settings/tree/main/docs/design). Rejected ideas and the reasons are in [TODO.md](https://github.com/andronics/settings/blob/main/TODO.md) under "Decided against".

- [0001](https://github.com/andronics/settings/blob/main/docs/design/0001-scope.md): the module's
  scope; sections are frozen; one error class.
