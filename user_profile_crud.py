from sqlalchemy.orm import Session
from models.models import UserProfileModel , UserModel
# from crud.user_crud import get_user_by_id


def get_profile_by_user_id(db: Session, user_id: int):
    return (
        db.query(UserProfileModel)
        .filter(UserProfileModel.user_id == user_id)
        .first()
    )

def create_profile(db: Session, user_id: int, profile):
    db_profile = UserProfileModel(
        user_id=user_id,
        fullname=profile.fullname,
        address=profile.address,
        phoneno=profile.phoneno,
        gender=profile.gender
    )
    
    db.add(db_profile)
    db.commit()     
    db.refresh(db_profile)
    return db_profile   

def update_profile(db: Session, user_id: int, profile):
    db_profile = get_profile_by_user_id(db, user_id)

    if not db_profile:
        return None

    db_profile.fullname = profile.fullname
    db_profile.address = profile.address
    db_profile.phoneno = profile.phoneno
    db_profile.gender = profile.gender      
    db.commit()
    db.refresh(db_profile)      
    return db_profile   

def delete_profile(db: Session, user_id: int):
    db_profile = get_profile_by_user_id(db, user_id)
    if not db_profile:
        return None
    db.delete(db_profile)
    db.commit()
    return db_profile


def patch_profile(db: Session, user_id: int, data: dict):
    db_profile = get_profile_by_user_id(db, user_id)
    
    if not db_profile:
        return None
    
    if "fullname" in data:
        db_profile.fullname = data["fullname"]
    if "address" in data:
        db_profile.address = data["address"]    
    if "phoneno" in data:
        db_profile.phoneno = data["phoneno"]
    if "gender" in data:
        db_profile.gender = data["gender"]
        
    db.commit()
    db.refresh(db_profile)  
    return db_profile
