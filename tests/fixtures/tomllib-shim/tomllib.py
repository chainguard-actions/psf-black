"""Compatibility shim for Python < 3.11, where the stdlib ``tomllib`` is missing.

Only put on PYTHONPATH when ``import tomllib`` fails for the runner's python3.
Delegates to ``tomli`` when available; otherwise raises lazily on use.
"""

try:
    from tomli import *  # noqa: F401,F403
    from tomli import load, loads, TOMLDecodeError  # noqa: F401
except ImportError:  # pragma: no cover

    class TOMLDecodeError(ValueError):
        pass

    def load(fp, **kwargs):
        raise ImportError("tomllib shim: install 'tomli' to parse TOML on Python < 3.11")

    def loads(s, **kwargs):
        raise ImportError("tomllib shim: install 'tomli' to parse TOML on Python < 3.11")
