# API Reference

## Public API

Import every name from `settings`. Anything else is private.

### Declaring

`Setting(key, default, help, secret=False, is_list=False, check=None, prefix="", aliases=(), is_section=False, fields=(), required=False)`

Pass everything after `help` by name. `prefix` is set by `Settings`, never by you.

| Argument | Meaning |
|---|---|
| `key` | Dotted, lower-case words of `[a-z0-9_]` |
| `default` | `str`, `int` or `bool`; sets the type. Lists and sections use `""` |
| `secret` | The value is a `secret.Secret`; str settings only |
| `is_list` | A tuple of str, from a YAML list or a comma-separated string |
| `check` | Called with the typed value; raises `ValueError` to refuse it, may return a replacement of the same type |
| `aliases` | Old keys, still read, each with a warning |
| `is_section` | The value is the YAML subtree at the key; with `is_list`, a tuple of them |
| `fields` | A list section's typed item fields |
| `required` | A field that must be set (fields only) |

`Settings(prefix, settings, *, default_path, extra_env=(), expand=False, expand_unset="error")` binds
the declarations to a variable prefix and a default config path. `extra_env` names prefixed variables
your application reads itself, so they raise no warning. `expand` turns on `${VAR}` and
`${VAR:-default}` in the config file; `$${` is a literal `${`. A default is literal text up to the first `}`: variables in it aren't expanded. An empty `<PREFIX>CONFIG` counts as unset.
A bad declaration raises `ValueError`.

Quote str, secret and list values in YAML: unquoted, YAML reads `0123456`, `1:30` or `NO` as a number
or boolean first, and the text you wrote is lost.

### Resolving

`Settings.resolve(path=None, environ=None, *, layers=None) -> Resolved` reads the config file and the
environment. `path` defaults to `<PREFIX>CONFIG`, else `default_path`; a missing file means defaults.
`environ` defaults to `os.environ`. `layers` replaces the file; passing both is a `ValueError`. Raises
`ConfigError`.

`Settings.read_file(path=None, environ=None) -> Layer` reads the config file alone, to combine with
layers of your own.

`Layer(data, source, where, origins={}, expand=False, secret_files=False, base_dir=None)` is a
YAML-shaped tree from one place. Never set `expand` or `secret_files` on data from a remote sender: it
could then read your environment or files.

### Results

`Resolved` has `values`, `sources` and `warnings`, and the typed accessors `str`, `int`, `bool`, `list`,
`secret`, `section` and `sections`. The wrong accessor raises `TypeError`; an undeclared key,
`KeyError`. `Value` is the type of a resolved value.

`Section` is a read-only, deep-frozen, hashable mapping. A `{secret_file: <path>}` leaf in it becomes a
`Secret`; a relative path resolves against the directory of the file that holds it.

`ConfigWarning(kind, name, message)` reports an `unknown` key or variable, an `alias` that is set, or an
`ignored` list variable. Settings never logs them; your application does:

```python
for warning in resolved.warnings:
    logger.warning("%s", warning)
```

### Checks

`port` (1 to 65535), `positive`, `non_negative`, and `one_of(*choices)`, which accepts any case and
returns the declared spelling.

### Errors

`ConfigError` (`category = "invalid"`, no subclasses): the configuration can't be read, or a value is
invalid. Messages are written to leave secret values out.

### Package

`__version__` and `__description__`.

## Stability

The public API follows [semantic versioning](https://semver.org/): breaking changes only in a major release (a minor one before 1.0), and they're announced in the CHANGELOG.

No public name is experimental or deprecated.
