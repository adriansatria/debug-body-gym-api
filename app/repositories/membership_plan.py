# CREATED BY NATHAN F

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.membership_plan import MembershipPlan


# CREATED BY NATHAN F
def fetchAll(db: Session) -> list[MembershipPlan]:
  query = select(MembershipPlan).order_by(MembershipPlan.plan_id)
  return list(db.scalars(query))


# CREATED BY NATHAN F
def fetch(db: Session, plan_id: int) -> MembershipPlan | None:
  query = select(MembershipPlan).where(MembershipPlan.plan_id == plan_id)
  return db.scalars(query).first()
