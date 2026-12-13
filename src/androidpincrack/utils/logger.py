"""Redacting application logger configuration."""

import logging


def configure_logger(level: int = logging.INFO) -> logging.Logger:
    """Configure a small stderr logger; callers must never pass secrets."""
    logger = logging.getLogger("androidpincrack")
    logger.setLevel(level)
    if not logger.handlers:
        handler = logging.StreamHandler()
        handler.setFormatter(logging.Formatter("%(levelname)s: %(message)s"))
        logger.addHandler(handler)
    return logger
