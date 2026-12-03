# Frequently Asked Questions

## Why is a file value missing its trailing newline?

`_FILE` and `secret_file` values lose all trailing whitespace.

## Why can't a section come from a plain variable?

A variable holds one string. Use `_FILE`; see [API Reference](API-Reference).

## How do I add a rule across two settings?

Check it in your application after `resolve()`: a `check` sees one value.
