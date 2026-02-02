from models.models import UserModel, UserProfileModel
from core.security import hash_password
from sqlalchemy.orm import Session


def get_all_users(db: Session):    
    return db.query(UserModel).filter(UserModel.is_deleted == False).all()

def get_user_by_id(db: Session, user_id: int):
    return (
        db.query(UserModel)
        .filter(UserModel.id == user_id, UserModel.is_deleted == False)
        .first()
    )

def get_user_by_identifier(db: Session, identifier: str):
    return db.query(UserModel).filter(
        (UserModel.username == identifier) |
        (UserModel.email == identifier)
    ).first()

def create_user(db: Session, user):
    db_user = UserModel(
        username=user.username,
        email=user.email,
        password=hash_password(user.password)  
    )
   
    if user.profile:
        db_user.profile = UserProfileModel(
            fullname=user.profile.fullname,
            address=user.profile.address,
            gender=user.profile.gender,
            phoneno=user.profile.phoneno
        )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def update_user(db: Session, user_id: int, user):
    db_user = get_user_by_id(db, user_id)

    if not db_user:
        return None

    db_user.username = user.username
    db_user.email = user.email
   
    if user.profile:
        if db_user.profile:
            db_user.profile.fullname = user.profile.fullname
            db_user.profile.address = user.profile.address
            db_user.profile.gender = user.profile.gender
            db_user.profile.phoneno = user.profile.phoneno
        else:
            db_user.profile = UserProfileModel(
                fullname=user.profile.fullname,
                address=user.profile.address,
                gender=user.profile.gender,
                phoneno=user.profile.phoneno
            )
            
    db.commit()
    db.refresh(db_user)
    return db_user

def delete_user(db: Session, user_id: int):
    db_user = get_user_by_id(db, user_id)

    if not db_user:
        return None

    db_user.is_deleted = True
    db.commit()
    return db_user

def patch_user(db: Session, user_id: int, data: dict):
    db_user = get_user_by_id(db, user_id)
    if not db_user:
        return None

    if "username" in data:
        db_user.username = data["username"]

    if "email" in data:
        db_user.email = data["email"]

    if "profile" in data:
        profile = data["profile"]

        if "fullname" in profile:
            db_user.profile.fullname = profile["fullname"]

        if "address" in profile:
            db_user.profile.address = profile["address"]

        if "gender" in profile:
            db_user.profile.gender = profile["gender"]

        if "phoneno" in profile:
            db_user.profile.phoneno = profile["phoneno"]

    db.commit()
    db.refresh(db_user)
    return db_user
