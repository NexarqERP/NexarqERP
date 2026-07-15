from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel, QHBoxLayout, QWidget


class Header(QWidget):

    def __init__(self):
        super().__init__()

        self.setFixedHeight(60)

        layout = QHBoxLayout(self)

        layout.setContentsMargins(20, 10, 20, 10)

        user = QLabel("محمد مختار")

        user.setStyleSheet("font-size:14px;")

        title = QLabel("نظام نيكسارك لإدارة المؤسسات")

        title.setAlignment(Qt.AlignCenter)

        title.setStyleSheet("""

            font-size:20px;

            font-weight:bold;

        """)

        layout.addWidget(user)

        layout.addStretch()

        layout.addWidget(title)