# CREATED BY ADRIAN S

from datetime import date

from pydantic import BaseModel, ConfigDict, Field
from app.schemas.membership_plan import MembershipPlanResponse


class SubscriptionCreate(BaseModel):
    member_id: int = Field(ge=1, le=2_147_483_647)
    plan_id: int = Field(ge=1, le=2_147_483_647)
    start_date: date
    end_date: date
    status: str = Field(min_length=1, max_length=20)


class SubscriptionResponse(BaseModel):
    subscription_id: int
    member_id: int
    membership_plan: MembershipPlanResponse
    start_date: date
    end_date: date
    status: str

    model_config = ConfigDict(from_attributes=True)
