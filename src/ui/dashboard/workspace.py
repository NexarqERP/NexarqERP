from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget


class Workspace(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        title = QLabel("مرحباً بك فى نظام Nexarq ERP")

        title.setAlignment(Qt.AlignCenter)

        title.setStyleSheet("""

            font-size:28px;

            font-weight:bold;

        """)

        layout.addStretch()

        layout.addWidget(title)

        layout.addStretch()