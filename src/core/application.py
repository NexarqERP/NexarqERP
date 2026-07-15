from pathlib import Path


class App:

    ROOT = Path(__file__).resolve().parents[2]

    SRC = ROOT / "src"

    DATABASE = ROOT / "nexarq.db"

    RESOURCES = SRC / "resources"

    CONFIG = SRC / "config"

    VERSION = "0.1.0"

    NAME = "Nexarq ERP"

    COMPANY = "Nexarq"