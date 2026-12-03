"""Launch the Holojan Translation Layer desktop application."""
import sys

from PySide6.QtWidgets import QApplication

from .main_window import MainWindow


def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("Holojan English Translation Layer")
    app.setOrganizationName("Rubia-flow")
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
