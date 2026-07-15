from pathlib import Path

from PySide6.QtGui import QFont


class ThemeManager:
    @staticmethod
    def load(app):
        base_path = Path(__file__).resolve().parent.parent

        style_file = base_path / "resources" / "styles" / "main.qss"

        if style_file.exists():
            with open(style_file, "r", encoding="utf-8") as f:
                app.setStyleSheet(f.read())

        app.setFont(QFont("Segoe UI", 10))