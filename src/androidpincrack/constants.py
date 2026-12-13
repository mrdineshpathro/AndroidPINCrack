"""Application-wide constants."""

from pathlib import Path

APP_NAME = "AndroidPINCrack"
VERSION = "2.1.0"
AUTHOR = "Dinesh Pathro"
MIN_PIN_LENGTH = 4
MAX_PIN_LENGTH = 16
DEFAULT_PBKDF2_ITERATIONS = 120_000
MAX_LAB_ATTEMPTS = 20
EXIT_OK = 0
EXIT_ERROR = 1
EXIT_USAGE = 2
CONFIG_PATH = Path.home() / ".config" / "androidpincrack" / "config.json"
DISCLAIMER = (
    "Educational research only. Synthetic fixtures only; not for real-device credential recovery."
)
