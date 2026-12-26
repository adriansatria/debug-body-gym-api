# CREATED BY NATHAN F

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.membership_plan import MembershipPlan
from app.repositories import membership_plan
from app.schemas.membership_plan import MembershipPlanCreate, MembershipPlanResponse
from app.schemas.response import ApiResponse

router = APIRouter(prefix='/membership-plan', tags=['Membership Plan'])

DB = Annotated[Session, Depends(get_db)]

# CREATED BY NATHAN F
def findById(
    plan_id: Annotated[int, Path(ge=1, le=2_147_483_647)], db: DB
) -> MembershipPlan:
    row = membership_plan.fetch(db, plan_id)
    if row is None:
        raise HTTPException(status_code=404, detail="Data paket membership tidak ditemukan")
    return row


Exists = Annotated[MembershipPlan, Depends(findById)]


# CREATED BY NATHAN F
@router.get("", response_model=ApiResponse[list[MembershipPlanResponse]])
def fetch(db: DB):
  return ApiResponse(message="Data berhasil dimuat", data=membership_plan.fetchAll(db))

# CREATED BY ADRIAN
@router.post("/store", response_model=ApiResponse[MembershipPlanResponse], status_code=status.HTTP_201_CREATED)
def store(data: MembershipPlanCreate, db: DB):
  row = membership_plan.store(db, data)
  return ApiResponse(message="Data berhasil dibuat", data=row)

# CREATED BY NATHAN F
@router.get("/{plan_id}", response_model=ApiResponse[MembershipPlanResponse])
def fetchById(row: Exists):
  return ApiResponse(message="Data berhasil dimuat", data=row)

# CREATED BY NATHAN F
@router.put("/{plan_id}", response_model=ApiResponse[MembershipPlanResponse])
def update(row: Exists, data: MembershipPlanCreate, db: DB):
  return ApiResponse(message="Data berhasil diubah", data=membership_plan.update(db, row, data))

# CREATED BY NATHAN F
@router.delete("/{plan_id}", response_model=ApiResponse[None], status_code=status.HTTP_200_OK)
def destroy(row: Exists, db: DB):
  membership_plan.destroy(db, row)
  return ApiResponse(message="Data berhasil dihapus")
