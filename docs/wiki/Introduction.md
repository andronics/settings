# Introduction

## What it is

A library for an application's configuration. The application declares each setting once (its key,
default and help), and settings resolves them all into typed values. It suits services configured by
a YAML file, environment variables and mounted secret files.

It doesn't log, fetch configuration over a network, or decide how a secret is held: a secret value is a
[`secret.Secret`](https://github.com/andronics/secret).

## How it works

Each setting takes the first of: its `<PREFIX><KEY>_FILE` variable, its `<PREFIX><KEY>` variable, the
YAML config file, its default. The default sets the type, and coercion is strict. `resolve()` returns a
`Resolved` with the values, where each came from, and warnings about what was ignored. The first
invalid value raises `ConfigError`.

## When not to use it

- You need nested records of your own objects: sections stay free-form or one level of typed fields.
- You need configuration from a network service: build a `Layer` yourself from what you fetched.
- You want values watched and reloaded: call `resolve()` again when you decide to.
