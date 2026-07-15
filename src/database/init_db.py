from sqlalchemy import select

from database.database import Base, SessionLocal, engine
from models.user import User


def init_database():
    Base.metadata.create_all(bind=engine)

    session = SessionLocal()

    try:
        user = session.execute(
            select(User).where(User.username == "admin")
        ).scalar_one_or_none()

        if user is None:
            admin = User(
                username="admin",
                password="1234",
                full_name="System Administrator",
                role="Administrator",
                is_active=1,
            )

            session.add(admin)
            session.commit()

    finally:
        session.close()