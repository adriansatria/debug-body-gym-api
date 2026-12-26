# CREATED BY NATHAN F

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.membership_plan import MembershipPlan
from app.schemas.membership_plan import MembershipPlanCreate

# CREATED BY NATHAN F
def fetchAll(db: Session) -> list[MembershipPlan]:
  query = select(MembershipPlan).order_by(MembershipPlan.plan_id)
  return list(db.scalars(query))

# CREATED BY NATHAN F
def fetch(db: Session, plan_id: int) -> MembershipPlan | None:
  query = select(MembershipPlan).where(MembershipPlan.plan_id == plan_id)
  return db.scalars(query).first()

# CREATED BY ADRIAN S
def store(db: Session, data: MembershipPlanCreate) -> MembershipPlan:
  row = MembershipPlan(**data.model_dump(exclude_unset=True))
  db.add(row)
  db.commit()
  db.refresh(row)
  return row

# CREATED BY NATHAN F
def update(db: Session, row: MembershipPlan, data: MembershipPlanCreate) -> MembershipPlan:
  for field, value in data.model_dump().items():
    setattr(row, field, value)
  db.commit()
  db.refresh(row)
  return row

# CREATED BY NATHAN F
def destroy(db: Session, row: MembershipPlan) -> None:
  db.delete(row)
  db.commit()
