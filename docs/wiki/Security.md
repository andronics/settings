# Security

## Threat model

settings is designed to keep secret values out of its errors, warnings and reprs; it isn't released yet,
so don't rely on that before 1.0.0. It trusts the
environment, the config file and the files they name: whoever can write them controls what the process
reads. It opens no ports.

A `Layer` built from a remote sender is not trusted: keep `expand` and `secret_files` off (the
default), so it can't read your environment or files. Out of scope: protecting a secret in memory, and
a `check` of your own that echoes a value.

## Secrets

- The library reads secrets only from the sources a setting declares, and never logs or stores them.
- CI scans every commit with gitleaks, and secrets in history fail the build.

settings holds no secrets of its own. Your application's secrets come from `_FILE` variables,
variables, the config file or `secret_file` leaves; rotate them where they are issued, then call
`resolve()` again or restart.

## Hardening

- **Supply chain:** dependencies are pinned in the lock file and updated weekly by Dependabot. GitHub Actions are pinned to commit SHAs.
- **Dependency auto-merge:** Dependabot patch updates get auto-merge queued by `dependabot-automerge.yml`: they still need a code owner's approval, then merge once CI passes.

- Prefer `_FILE` variables to plain variables for secrets, and restrict the files' permissions.
- YAML is read with `yaml.safe_load` only.
- Known gaps: a NUL byte in a file path raises `ValueError`, and very deeply nested YAML raises
  `RecursionError`, instead of `ConfigError`.

## Reporting a vulnerability

Report privately through [GitHub security advisories](https://github.com/andronics/settings/security/advisories/new), never in a public issue.
