# CREATED BY ADRIAN S

from datetime import date

from sqlalchemy import Date, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import TYPE_CHECKING

from app.database import Base

if TYPE_CHECKING:
    from app.models.subscription import Subscription


class Member(Base):
    __tablename__ = "members"

    member_id: Mapped[int] = mapped_column(primary_key=True)
    full_name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str | None] = mapped_column(String(100))
    phone: Mapped[str] = mapped_column(String(20))
    join_date: Mapped[date] = mapped_column(
        Date, server_default=func.current_date()
    )
    trainer_id: Mapped[int]
    subcriptions: Mapped[list["Subscription"]] = relationship(
        order_by="Subscription.start_date.desc()", viewonly=True
    )