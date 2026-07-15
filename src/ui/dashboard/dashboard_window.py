from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QHBoxLayout,
    QMainWindow,
    QVBoxLayout,
    QWidget,
)

from config.settings import APP_NAME, WINDOW_HEIGHT, WINDOW_WIDTH

from ui.dashboard.header import Header
from ui.dashboard.sidebar import Sidebar
from ui.dashboard.workspace import Workspace


class DashboardWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle(APP_NAME)

        self.resize(WINDOW_WIDTH, WINDOW_HEIGHT)

        central = QWidget()

        central.setLayoutDirection(Qt.RightToLeft)

        self.setCentralWidget(central)

        root = QVBoxLayout(central)

        root.setContentsMargins(0, 0, 0, 0)

        root.setSpacing(0)

        root.addWidget(Header())

        body = QHBoxLayout()

        body.setContentsMargins(0, 0, 0, 0)

        body.setSpacing(0)

        body.addWidget(Workspace())

        body.addWidget(Sidebar())

        root.addLayout(body)