# CREATED BY ADRIAN S

from datetime import date

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.schemas.subscription import SubscriptionResponse


class MemberCreate(BaseModel):
    full_name: str = Field(min_length=1, max_length=100)
    email: EmailStr = Field(max_length=100)
    phone: str | None = Field(default=None, max_length=20)
    join_date: date | None = None
    trainer_id: int | None = Field(default=None, ge=1, le=2_147_483_647)


class MemberResponse(BaseModel):
    member_id: int
    full_name: str
    email: str
    phone: str | None
    join_date: date | None
    trainer_id: int | None
    subcriptions: list[SubscriptionResponse]

    model_config = ConfigDict(from_attributes=True)