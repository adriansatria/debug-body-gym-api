# CREATED BY ADRIAN S

from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class MembershipPlanCreate(BaseModel):
    plan_name: str = Field(min_length=1, max_length=50)
    duration_months: int = Field(ge=1, le=2_147_483_647)
    price: Decimal = Field(ge=0, max_digits=10, decimal_places=2)
    description: str | None = None


class MembershipPlanResponse(BaseModel):
    plan_id: int
    plan_name: str
    duration_months: int
    price: Decimal
    description: str | None

    model_config = ConfigDict(from_attributes=True)
