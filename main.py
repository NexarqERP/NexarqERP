import sys
from pathlib import Path

from PySide6.QtWidgets import QApplication

PROJECT_ROOT = Path(__file__).parent
SRC_PATH = PROJECT_ROOT / "src"

if str(SRC_PATH) not in sys.path:
    sys.path.insert(0, str(SRC_PATH))

from database.init_db import init_database
from ui.login.login_window import LoginWindow


def main():
    app = QApplication(sys.argv)

    # إنشاء قاعدة البيانات والجداول إذا لم تكن موجودة
    init_database()

    # تشغيل نافذة تسجيل الدخول
    window = LoginWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()