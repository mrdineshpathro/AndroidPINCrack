"""Optional PySide6 desktop entry point; deliberately lazy-loaded."""


def run_gui() -> None:
    """Open a minimal educational desktop window if PySide6 is installed."""
    try:
        from PySide6.QtWidgets import (  # type: ignore[import-not-found]
            QApplication,
            QLabel,
            QMainWindow,
        )
    except ImportError as exc:
        from androidpincrack.exceptions import OptionalDependencyError

        raise OptionalDependencyError(
            "Install androidpincrack[gui] to use the desktop interface"
        ) from exc
    app = QApplication([])
    window = QMainWindow()
    window.setWindowTitle("AndroidPINCrack · Research Lab")
    window.setCentralWidget(
        QLabel("Synthetic educational research only. No device credential recovery.")
    )
    window.resize(720, 420)
    window.show()
    app.exec()
