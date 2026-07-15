from sqlalchemy import Column, Integer, String

from database.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)

    username = Column(String(50), unique=True, nullable=False)

    password = Column(String(255), nullable=False)

    full_name = Column(String(100))

    role = Column(String(50))

    is_active = Column(Integer, default=1)