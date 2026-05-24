from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field

# * Fields that are not required have default values


class UserBase(BaseModel):
    username: str = Field(min_length=1, max_length=50)
    email: EmailStr = Field(max_length=120)


class UserCreate(UserBase):
    pass

class UserUpdate(UserBase):
    # * Override the fields to make them optional for update
    username: str | None = Field(default=None, min_length=1, max_length=50)
    email: EmailStr | None = Field(default=None, max_length=120)
    image_file: str | None = Field(default=None, max_length=200)


class UserResponse(UserBase):
    # * Will be used when we add database and will
    # * need to access attributes of the model
    # * using dot notation (user.id instead of user["id"])
    model_config = ConfigDict(from_attributes=True)

    id: int
    image_file: str | None
    image_path: str


class PostBase(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    content: str = Field(min_length=1)
    # author: str = Field(min_length=1, max_length=50)


class PostCreate(PostBase):
    user_id: int


class PostUpdate(PostBase):
    # * Override the fields to make them optional for update
    title: str | None = Field(default=None, min_length=1, max_length=100)
    content: str | None = Field(default=None, min_length=1)


class PostResponse(PostBase):
    # * Will be used when we add database and will
    # * need to access attributes of the model
    # * using dot notation (post.id instead of post["id"])
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    date_posted: datetime
    author: UserResponse
