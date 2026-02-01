from typing import List
from pydantic import BaseModel, Field


class UserShort(BaseModel):
    id: int
    name: str


class UserProfile(BaseModel):
    id: int
    name: str
    followers: List[UserShort]
    following: List[UserShort]


class UserProfileResponse(BaseModel):
    result: bool = True
    user: UserProfile


class UserCreate(BaseModel):
    name: str = Field(..., min_length=1)


class CurrentUserResponse(BaseModel):
    result: bool = True
    user: UserProfile
