from datetime import date

from pydantic import BaseModel, ConfigDict, EmailStr, Field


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

    model_config = ConfigDict(from_attributes=True)


class MemberFilter(BaseModel):
    full_name: str | None = None
    email: str | None = None
    phone: str | None = None
    join_date: date | None = None
    # trainer_id: int | None = Field(default=None, ge=1, le=2_147_483_647)
    # skip: int = Field(default=0, ge=0, le=2_147_483_647)
    # limit: int = Field(default=10, ge=1, le=100)

    model_config = ConfigDict(extra="forbid")