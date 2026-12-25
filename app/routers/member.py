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

# CREATED BY ADRIAN S
def findById(
    member_id: Annotated[int, Path(ge=1, le=2_147_483_647)], db: DB
) -> Member:
    row = member.fetch(db, member_id)
    if row is None:
        raise HTTPException(status_code=404, detail="Data member tidak ditemukan")
    return row


Exists = Annotated[Member, Depends(findById)]


# CREATED BY ADRIAN S
@router.get("", response_model=ApiResponse[list[MemberResponse]])
def fetch(db: DB):
  return ApiResponse(message="Data berhasil dimuat", data=member.fetchAll(db))

# CREATED BY ADRIAN S
@router.get("/{member_id}", response_model=ApiResponse[MemberResponse])
def fetchById(row: Exists):
  return ApiResponse(message="Data berhasil dimuat", data=row)

# CREATED BY ADRIAN S
@router.post("/store", response_model=ApiResponse[MemberResponse], status_code=status.HTTP_201_CREATED)
def store(data: MemberCreate, db: DB):
  row = member.store(db, data)
  return ApiResponse(message="Data berhasil ditambahkan", data=row)

# CREATED BY NATHAN F
@router.put("/{member_id}", response_model=ApiResponse[MemberResponse])
def update(row: Exists, data: MemberCreate, db: DB):
  return ApiResponse(message="Data berhasil diubah", data=member.update(db, row, data))

# CREATED BY NATHAN F
@router.delete("/{member_id}", response_model=ApiResponse[None])
def destroy(row: Exists, db: DB):
  member.destroy(db, row)
  return ApiResponse(message="Data berhasil dihapus")
