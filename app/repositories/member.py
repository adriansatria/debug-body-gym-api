# CREATED BY ADRIAN S

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.member import Member
from app.schemas.member import MemberCreate

# CREATED BY ADRIAN S
def fetchAll(db: Session) -> list[Member]:
  query = select(Member)

  query = query.order_by(Member.member_id)
  return list(db.scalars(query))

# CREATED BY ADRIAN S
def fetch(db: Session, member_id: int) -> Member | None:
  query = select(Member).where(Member.member_id == member_id)
  return db.scalars(query).first()

# CREATED BY ADRIAN S
def store(db: Session, data: MemberCreate) -> Member:
  row = Member(**data.model_dump(exclude_unset=True))
  db.add(row)
  db.commit()
  db.refresh(row)
  return row

# CREATED BY NATHAN F
def update(db: Session, row: Member, data: MemberCreate) -> Member:
  for field, value in data.model_dump(exclude_unset=True).items():
    setattr(row, field, value)
  db.commit()
  db.refresh(row)
  return row

# CREATED BY NATHAN F
def destroy(db: Session, row: Member) -> None:
  db.delete(row)
  db.commit()
