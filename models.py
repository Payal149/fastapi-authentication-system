from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship, declarative_base
from sqlalchemy.sql import func

Base = declarative_base()

class UserModel(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    username = Column(String(50), nullable=False)
    email = Column(String(50), nullable=False, unique=True)
    password= Column(String(250), nullable=False)

    is_deleted = Column(Boolean, default=False)
   
    created_at = Column(DateTime, server_default=func.now())

    profile = relationship("UserProfileModel",
        back_populates="user",
        uselist=False
        )

class UserProfileModel(Base):
    __tablename__ = "user_profile"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    fullname = Column(String(100), nullable=False)
    address = Column(String(200), nullable=False)
    phoneno = Column(String(15), nullable=False)
    gender = Column(Enum('Male', 'Female', 'Other', name='gender_enum'), nullable=False)    
    
    user = relationship("UserModel", back_populates="profile")

