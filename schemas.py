from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field

# * Fields that are not required have default values


class UserBase(BaseModel):
    username: str = Field(min_length=1, max_length=50)
    email: EmailStr = Field(max_length=120)


class UserCreate(UserBase):
    pass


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


class PostResponse(PostBase):
    # * Will be used when we add database and will
    # * need to access attributes of the model
    # * using dot notation (post.id instead of post["id"])
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    date_posted: datetime
    author: UserResponse
