from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSpacerItem,
    QSizePolicy,
)


class Header(QFrame):
    def __init__(self):
        super().__init__()

        self.setObjectName("Header")

        self.setFixedHeight(70)

        layout = QHBoxLayout(self)

        layout.setContentsMargins(20, 10, 20, 10)

        # شعار البرنامج
        title = QLabel("NEXARQ ERP")
        title.setObjectName("AppTitle")

        # فاصل
        spacer = QSpacerItem(
            40,
            20,
            QSizePolicy.Expanding,
            QSizePolicy.Minimum,
        )

        # المستخدم
        user = QLabel("مدير النظام")
        user.setObjectName("UserName")

        # زر تسجيل الخروج
        logout = QPushButton("تسجيل الخروج")
        logout.setObjectName("LogoutButton")

        layout.addWidget(title)

        layout.addItem(spacer)

        layout.addWidget(user)

        layout.addSpacing(15)

        layout.addWidget(logout)

        layout.setAlignment(Qt.AlignVCenter)