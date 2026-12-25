from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.member import Member
from app.schemas.member import MemberCreate, MemberFilter

def fetchAll(db: Session) -> list[Member]:
  query = select(Member)

  query = query.order_by(Member.member_id)
  return list(db.scalars(query))

def fetch(db: Session, member_id: int) -> Member | None:
  query = select(Member).where(Member.member_id == member_id)
  return db.scalars(query).first()

def store(db: Session, data: MemberCreate) -> Member:
  row = Member(**data.model_dump(exclude_unset=True))
  db.add(row)
  db.commit()
  db.refresh(row)
  return row

def delete(db: Session, member: Member) -> None:
  db.delete(member)
  db.commit()
