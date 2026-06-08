from datetime import datetime
from pathlib import Path

from sqlalchemy import DateTime, Index, Integer, String, create_engine, delete
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker
from utils.configuration import get_app_setting


BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / get_app_setting("database.file_name")
DATABASE_URL = f"sqlite:///{DB_PATH}"
USER_LOGS_TABLE = get_app_setting("database.user_logs_table")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)


class Base(DeclarativeBase):
    pass


class UserLog(Base):
    __tablename__ = USER_LOGS_TABLE
    __table_args__ = (
        Index("idx_id", "id"),
        Index("idx_user_name", "user_name"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_name: Mapped[str] = mapped_column(String, nullable=False)
    message_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    command_type: Mapped[str | None] = mapped_column(String, nullable=True)
    bot_message: Mapped[str | None] = mapped_column(String, nullable=True)


def init_database():
    Base.metadata.create_all(engine)


def remember_user_command(user_name, tg_command_type, bot_message=None):
    with SessionLocal() as session:
        session.add(
            UserLog(
                user_name=user_name,
                command_type=tg_command_type,
                bot_message=bot_message,
            )
        )
        session.commit()


def delete_row(row_id):
    with SessionLocal() as session:
        session.execute(delete(UserLog).where(UserLog.id == row_id))
        session.commit()
