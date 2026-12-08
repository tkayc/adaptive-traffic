"""Configure the standard library logger from application settings."""

from __future__ import annotations

import logging

from traffic.utils.config import LogLevel, LoggingSettings

_LOG_LEVELS: dict[LogLevel, int] = {
    "DEBUG": logging.DEBUG,
    "INFO": logging.INFO,
    "WARNING": logging.WARNING,
    "ERROR": logging.ERROR,
    "CRITICAL": logging.CRITICAL,
}


def configure_logging(settings: LoggingSettings) -> None:
    """Set the root logger level and format from config.

    If the process already has handlers (for example under pytest), only the
    root level is updated.
    """
    level = _LOG_LEVELS[settings.level]
    logging.basicConfig(level=level, format=settings.format)
    logging.getLogger().setLevel(level)


def get_logger(name: str) -> logging.Logger:
    """Return a named logger. Call :func:`configure_logging` once at startup."""
    return logging.getLogger(name)
