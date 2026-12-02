from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_serializer

from .utils import friendly_date


# Schemas for Users and Posts
class UserBase(BaseModel):
    username: str = Field(min_length=2, max_length=50)
    email: EmailStr = Field(max_length=50)


# Schemas for creating and updating users
class UserCreate(UserBase):
    password: str = Field(min_length=8)


# Schemas for public and private user data
class UserPublic(BaseModel):
    # Lets Pydantic build this schema directly from a database model's attributes.
    model_config = ConfigDict(from_attributes=True)

    id: int
    username: str
    image_file: str | None
    image_path: str


class UserPrivate(UserPublic):
    email: EmailStr


class UserUpdate(BaseModel):
    username: str | None = Field(default=None, min_length=2, max_length=50)
    email: EmailStr | None = Field(default=None, max_length=50)
    image_file: str | None = Field(default=None, min_length=1, max_length=200)


class Token(BaseModel):
    access_token: str
    token_type: str


class PostBase(BaseModel):
    title: str = Field(min_length=1, max_length=500)
    content: str = Field(min_length=1, max_length=9999)


class PostCreate(PostBase):
    user_id: int  # TEMPORARY


class PostUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=500)
    content: str | None = Field(default=None, min_length=1, max_length=9999)


class PostResponse(PostBase):
    # Lets Pydantic build this schema directly from a database model's attributes.
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    date_posted: datetime
    author: UserPublic

    # Serialize the date_posted field using the friendly_date function
    @field_serializer("date_posted")
    def serialize_date_posted(self, value: datetime) -> str:
        return friendly_date(value)
