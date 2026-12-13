"""Typed application errors."""


class AndroidPINCrackError(Exception):
    """Base class for expected application errors."""


class ValidationError(AndroidPINCrackError, ValueError):
    """An input violates a documented safety or format constraint."""


class ConfigurationError(AndroidPINCrackError):
    """Configuration cannot safely be loaded or validated."""


class OptionalDependencyError(AndroidPINCrackError, ImportError):
    """An optional feature dependency is unavailable."""
