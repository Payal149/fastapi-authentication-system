from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from core.dependencies import get_db
from core.auth_dependency import get_current_user

from app_schemas import (
    UserAdd,
    UserList,
    UserPatch,
    UserProfileAdd
)

from crud import user_crud, user_profile_crud

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.get("/", response_model=List[UserList])
def get_users(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return user_crud.get_all_users(db)


@router.post("/", response_model=UserList)
def create_user(
    user: UserAdd,
    db: Session = Depends(get_db)
):
    return user_crud.create_user(db, user)


@router.get("/{user_id}", response_model=UserList)
def get_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    db_user = user_crud.get_user_by_id(db, user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user


@router.patch("/{user_id}", response_model=UserList)
def patch_user(
    user_id: int,
    user: UserPatch,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    data = user.model_dump(exclude_unset=True)

    if "profile" in data and user.profile:
        data["profile"] = user.profile.model_dump(exclude_unset=True)

    db_user = user_crud.patch_user(db, user_id, data)

    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")

    return db_user


@router.patch("/{user_id}/profile")
def patch_profile(
    user_id: int,
    profile: UserProfileAdd,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    data = profile.model_dump(exclude_unset=True)

    db_profile = user_profile_crud.patch_profile(db, user_id, data)
    if not db_profile:
        raise HTTPException(status_code=404, detail="Profile not found")

    return db_profile


@router.put("/{user_id}", response_model=UserList)
def update_user(
    user_id: int,
    user: UserAdd,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    db_user = user_crud.update_user(db, user_id, user)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user


@router.delete("/{user_id}")
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    db_user = user_crud.delete_user(db, user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "User deleted successfully"}
