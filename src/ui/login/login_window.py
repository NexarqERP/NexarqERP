from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QLabel,
    QLineEdit,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from sqlalchemy import select

from config.settings import APP_NAME, WINDOW_HEIGHT, WINDOW_WIDTH
from database.database import SessionLocal
from models.user import User
from ui.dashboard.dashboard_window import DashboardWindow


class LoginWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle(APP_NAME)
        self.resize(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2)

        self.dashboard = None

        self.build_ui()

    def build_ui(self):

        central_widget = QWidget()

        self.setCentralWidget(central_widget)

        layout = QVBoxLayout()

        layout.setAlignment(Qt.AlignCenter)

        title = QLabel(APP_NAME)

        title.setAlignment(Qt.AlignCenter)

        font = QFont()

        font.setPointSize(20)

        font.setBold(True)

        title.setFont(font)

        self.username = QLineEdit()

        self.username.setPlaceholderText("Username")

        self.password = QLineEdit()

        self.password.setPlaceholderText("Password")

        self.password.setEchoMode(QLineEdit.Password)

        button = QPushButton("Login")

        button.clicked.connect(self.login)

        layout.addWidget(title)

        layout.addWidget(self.username)

        layout.addWidget(self.password)

        layout.addWidget(button)

        central_widget.setLayout(layout)

    def login(self):

        session = SessionLocal()

        try:

            user = session.execute(
                select(User).where(
                    User.username == self.username.text(),
                    User.password == self.password.text(),
                    User.is_active == 1,
                )
            ).scalar_one_or_none()

            if user:

                self.dashboard = DashboardWindow()

                self.dashboard.show()

                self.close()

        finally:

            session.close()