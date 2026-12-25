from datetime import date

from sqlalchemy import Date, ForeignKey, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Member(Base):
    __tablename__ = "members"

    member_id: Mapped[int] = mapped_column(primary_key=True)
    full_name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str | None] = mapped_column(String(100))
    phone: Mapped[str] = mapped_column(String(20))
    join_date: Mapped[date] = mapped_column(
        Date, server_default=func.current_date()
    )
    trainer_id: Mapped[int] = mapped_column(ForeignKey("trainers.trainer_id"))