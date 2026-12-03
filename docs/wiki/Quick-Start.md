# Quick Start

From nothing to resolved settings in a few minutes. Everything else is in [API Reference](API-Reference).

## Prerequisites

- Python >= 3.13 and [uv](https://docs.astral.sh/uv/)
- git, to fetch settings and `secret` (both are installed from GitHub, not PyPI)

## Install

```sh
uv add "settings @ git+https://github.com/andronics/settings"
```

If your project also imports `secret`, declare it with exactly the URL and tag that settings pins
(`git+https://github.com/andronics/secret@v1.0.0`): uv refuses two spellings of one package. PyPI's
`secret` and `settings` are unrelated projects.

## First run

```python
from pathlib import Path

from settings import Setting, Settings, port

SETTINGS = Settings(
    "APP_",
    [
        Setting("listen.port", 8080, "Port to listen on.", check=port),
        Setting("api.token", "", "Token for the API.", secret=True),
    ],
    default_path=Path("/etc/app/config.yaml"),
)

resolved = SETTINGS.resolve(environ={"APP_LISTEN_PORT": "9000", "APP_API_TOKEN": "t0ken"})
print(resolved.int("listen.port"), resolved.sources["listen.port"])
print(resolved.secret("api.token"))
```

It prints `9000 APP_LISTEN_PORT`, then the mask rather than the token. Leave `environ` out to read the
real environment.

## Next steps

- [API Reference](API-Reference): the public API
- [Troubleshooting](Troubleshooting) if something doesn't work
