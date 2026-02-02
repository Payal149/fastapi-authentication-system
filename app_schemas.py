from pydantic import BaseModel, EmailStr
from typing import Optional,List,Literal

class UserProfileAdd(BaseModel):
    fullname: Optional[str] = None
    address: Optional[str] = None
    gender: Optional[Literal['Male', 'Female', 'Other']]
    phoneno: Optional[str] = None

class LoginRequest(BaseModel):
    identifier: str
    password: str

class UserProfileList(BaseModel):
    id: int   
    fullname: Optional[str] = None
    address: Optional[str]= None
    gender: Optional[str] = None
    phoneno: Optional[str] = None

class UserProfilePatch(BaseModel):
    fullname: Optional[str] = None
    address: Optional[str] = None
    gender: Optional[Literal['Male', 'Female', 'Other']] = None
    phoneno: Optional[str] = None
    
    
    class Config:
        from_attributes = True

class UserAdd(BaseModel):
    username: str
    email: EmailStr
    password: str
    profile: Optional[UserProfileAdd] = None

class UserList(BaseModel):
    id: int
    username: str
    email: EmailStr
    profile: Optional[UserProfileList] = None

    class Config:
        from_attributes = True

class UserPatch(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    profile: Optional[UserProfileAdd] = None
    
    

