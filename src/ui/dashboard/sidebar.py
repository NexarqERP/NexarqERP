from PySide6.QtCore import Qt
from PySide6.QtWidgets import QPushButton, QVBoxLayout, QWidget


class Sidebar(QWidget):
    def __init__(self):
        super().__init__()

        self.setObjectName("Sidebar")

        self.setFixedWidth(240)

        layout = QVBoxLayout(self)

        layout.setContentsMargins(10, 10, 10, 10)

        layout.setSpacing(8)

        menus = [
            "🏠 الرئيسية",
            "👥 العملاء",
            "🚚 الموردون",
            "🐔 المزارع",
            "🥚 المنتجات",
            "📦 المخزن",
            "🚛 السيارات",
            "💰 المبيعات",
            "💵 التحصيل",
            "📊 التقارير",
            "⚙ الإعدادات",
        ]

        for text in menus:

            button = QPushButton(text)

            button.setCursor(Qt.PointingHandCursor)

            button.setMinimumHeight(45)

            button.setLayoutDirection(Qt.RightToLeft)

            layout.addWidget(button)

        layout.addStretch()