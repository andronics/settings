"""Layered settings: each declared once, resolved from a file variable, the environment, a YAML
file or its default
"""

from importlib.metadata import PackageNotFoundError, metadata, version

from settings._settings import (
    ConfigError,
    ConfigWarning,
    Layer,
    Resolved,
    Section,
    Setting,
    Settings,
    Value,
    non_negative,
    one_of,
    port,
    positive,
)

try:
    __version__ = version("settings")
    # pyproject.toml's description, read rather than repeated as a literal ruff would have to wrap.
    __description__ = metadata("settings")["Summary"]
except PackageNotFoundError:  # pragma: no cover - a source tree that was never installed
    __version__ = "0+unknown"
    __description__ = ""

__all__ = [
    "ConfigError",
    "ConfigWarning",
    "Layer",
    "Resolved",
    "Section",
    "Setting",
    "Settings",
    "Value",
    "__description__",
    "__version__",
    "non_negative",
    "one_of",
    "port",
    "positive",
]
