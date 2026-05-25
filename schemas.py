from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field

# * Fields that are not required have default values


class Token(BaseModel):
    access_token: str
    token_type: str


class UserBase(BaseModel):
    username: str = Field(min_length=1, max_length=50)
    email: EmailStr = Field(max_length=120)


class UserCreate(UserBase):
    password: str = Field(min_length=6)


class UserUpdate(UserBase):
    # * Override the fields to make them optional for update
    username: str | None = Field(default=None, min_length=1, max_length=50)
    email: EmailStr | None = Field(default=None, max_length=120)


class UserPublicResponse(UserBase):
    # * Will be used when we add database and will
    # * need to access attributes of the model
    # * using dot notation (user.id instead of user["id"])
    model_config = ConfigDict(from_attributes=True)

    id: int
    username: str
    image_file: str | None
    image_path: str


class UserPrivateResponse(UserPublicResponse):
    # * Inherits all fields from UserPublicResponse and adds email
    email: EmailStr


class PostBase(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    content: str = Field(min_length=1)
    # author: str = Field(min_length=1, max_length=50)


class PostCreate(PostBase):
    pass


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
    author: UserPublicResponse


class PaginatedPostsResponse(BaseModel):
    posts: list[PostResponse]
    total: int
    skip: int
    limit: int
    has_more: bool


class ForgotPasswordRequest(BaseModel):
    email: EmailStr = Field(max_length=120)


class ResetPasswordRequest(BaseModel):
    token: str
    new_password: str = Field(min_length=8)


class ChangePasswordRequest(BaseModel):
    current_password: str
    new_password: str = Field(min_length=8)
