from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, Query, status
from sqlalchemy.orm import Session

from app.repositories import member
from app.database import get_db
from app.models.member import Member
from app.schemas.response import ApiResponse
from app.schemas.member import MemberCreate, MemberResponse

router = APIRouter(prefix='/member', tags=['Member'])

DB = Annotated[Session, Depends(get_db)]

def findById(
    member_id: Annotated[int, Path(ge=1, le=2_147_483_647)], db: DB
) -> Member:
    row = member.fetch(db, member_id)
    if row is None:
        raise HTTPException(status_code=404, detail="Data member tidak ditemukan")
    return row


Exists = Annotated[Member, Depends(findById)]

@router.get("", response_model=ApiResponse[list[MemberResponse]])
def fetch(db: DB):
  return ApiResponse(message="Data berhasil dimuat", data=member.fetchAll(db))

@router.post("/store", response_model=ApiResponse[MemberResponse], status_code=status.HTTP_201_CREATED)
def store(data: MemberCreate, db: DB):
  row = member.store(db, data)
  return ApiResponse(message="Data berhasil ditambahkan", data=row)

@router.delete("/{member_id}", response_model=ApiResponse[None])
def destroy(row: Exists, db: DB):
  member.delete(db, row)
  return ApiResponse(message="Data berhasil dihapus")
