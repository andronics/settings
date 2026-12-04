# Troubleshooting

## Diagnostics

settings has no logger and no debug switch. Read `Resolved.sources` for where each value came
from, and `Resolved.warnings` for what was ignored.

## Common problems

Every `ConfigError` message names the setting or file.

### "cannot read ..."

A config file, `_FILE` or `secret_file` is missing, unreadable or not UTF-8. Check the path and
permissions. A missing config file alone is not an error.

### "cannot parse ..." or "the top level must be a mapping"

The YAML is invalid at the line and column given, or isn't a mapping at the top. With no line and
column, a value can't be built: look for an impossible date, an explicit tag or a very long number.

### "expected int" (or bool, str, list)

Coercion is strict. Booleans are `true/false`, `yes/no`, `on/off` or `1/0`.

### "is not a TCP port", "must be greater than 0", "expected one of ..."

A `check` refused the value.

### "its check returned ..." or "a check can't replace a secret setting's value"

Your `check` returned the wrong type, or a replacement for a secret. Return `None` to keep the value.

### "is set, but a section is read from a YAML file"

A section has no plain variable. Set `<VARIABLE>_FILE`, or for typed list items
`<VARIABLE>_<N>_<FIELD>`.

### "set as both ... and its old name ..."

A key and its alias are set to different values. Remove the old name.

### "a required field, not set" or "... is not set, but ... is"

A list item lacks a required field. Indexed items start at 0.

### "expected a section", "expected a list of sections", "a section holds ...", "keys are strings"

The YAML has the wrong shape. Quote keys that YAML reads as numbers or booleans.

### "refers back to ..."

A YAML alias sits inside its own anchor.

### "secret_file ..." errors

The leaf needs a path as a string, `~` isn't expanded, a relative path needs a file to resolve
against, remote layers can't name files, and a non-secret field can't hold one.

### "${...} is not set and has no default" or "a ${ ... isn't ${NAME}"

Set the variable, give a default, or write `$${` for a literal `${`.

### "not a usable path"

A path from a variable or a `secret_file` leaf holds a NUL byte.

### "nested too deeply"

The YAML is too deep to load, or a section is more than 100 levels deep.
