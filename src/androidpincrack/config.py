"""Minimal, safe JSON configuration handling (no executable deserialization)."""

import json
from dataclasses import asdict, dataclass
from pathlib import Path

from androidpincrack.constants import CONFIG_PATH
from androidpincrack.exceptions import ConfigurationError


@dataclass(frozen=True)
class AppConfig:
    """Non-sensitive display and policy preferences."""

    theme: str = "dark"
    min_pin_length: int = 6
    min_password_length: int = 12
    max_lab_attempts: int = 5

    def __post_init__(self) -> None:
        if self.theme not in {"dark", "light", "auto"}:
            raise ValueError("theme must be dark, light, or auto")
        if not 4 <= self.min_pin_length <= 16:
            raise ValueError("min_pin_length must be between 4 and 16")
        if not 1 <= self.max_lab_attempts <= 20:
            raise ValueError("max_lab_attempts must be between 1 and 20")
        if not 8 <= self.min_password_length <= 256:
            raise ValueError("min_password_length must be between 8 and 256")


def load_config(path: Path = CONFIG_PATH) -> AppConfig:
    """Read a JSON config; malformed or unknown fields fail closed."""
    if not path.exists():
        return AppConfig()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("top-level JSON must be an object")
        allowed = set(AppConfig.__dataclass_fields__)
        if data.keys() - allowed:
            raise ValueError("unknown configuration key")
        return AppConfig(**data)
    except (OSError, ValueError, TypeError, json.JSONDecodeError) as exc:
        raise ConfigurationError(f"Cannot load config at {path}: {exc}") from exc


def save_config(config: AppConfig, path: Path = CONFIG_PATH) -> None:
    """Write config atomically with user-only permissions where supported."""
    temp = path.with_suffix(path.suffix + ".tmp")
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        temp.write_text(json.dumps(asdict(config), indent=2) + "\n", encoding="utf-8")
        try:
            temp.chmod(0o600)
        except OSError:
            pass
        temp.replace(path)
    except OSError as exc:
        try:
            temp.unlink(missing_ok=True)
        except OSError:
            pass
        raise ConfigurationError(f"Cannot write config: {exc}") from exc
