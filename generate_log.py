"""Repository-root entry point for the dated API logging automation.

This module preserves the import path used by lab/grading clients while the
implementation remains in :mod:`lib.generate_log`.
"""

from lib.generate_log import (
    DEFAULT_API_URL,
    fetch_data,
    generate_log,
    main,
    run_automation,
)

__all__ = [
    "DEFAULT_API_URL",
    "fetch_data",
    "generate_log",
    "run_automation",
    "main",
]


if __name__ == "__main__":
    raise SystemExit(main())