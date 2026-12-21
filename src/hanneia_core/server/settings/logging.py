# src\hanneia_core\server\settings\logging.py

import logging

from hanneia_core.server.settings.config import get_settings


def setup_logging() -> None:
    """Configure the application logging system."""

    settings = get_settings()

    log_level = getattr(logging, settings.log_level)

    logging.basicConfig(
        level=log_level,
        format=("%(asctime)s | %(levelname)s | %(name)s | %(message)s"),
        datefmt="%Y-%m-%d %H:%M:%S",
        force=True,
    )


def get_logger(name: str) -> logging.Logger:
    """Return a logger for the specified module."""

    return logging.getLogger(name)
