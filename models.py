# * __future__ import annotations is used to enable the use of
# * type hints for classes that are defined later in the code. This
# * allows us to use the Post class in the User class before it is defined.
from __future__ import annotations

from datetime import UTC, datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base
from config import settings


class User(Base):
    __tablename__ = "users"

    # * Mapped[int] means that this is a mapped column
    # * of type int. It is used for type hinting and to
    # * tell SQLAlchemy that this is a column in the
    # * database. The actual column is defined using
    # * mapped_column() which takes the type of the
    # * column and other parameters like primary_key,
    # * unique, nullable, etc.

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    username: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(200), nullable=False)
    image_file: Mapped[str | None] = mapped_column(
        String(200),
        nullable=True,
        default=None,
    )

    # * One to Many relationship
    # * back_populates is used to tell SQLAlchemy that
    # * this is a bidirectional relationship and that
    # * the other side of the relationship is defined
    # * in the Post model using the author attribute.
    #
    # * This allows us to access the posts of a user
    # * using user.posts and to access the author of
    # * a post using post.author.
    #
    # * cascade="all, delete-orphan" means that when
    # * a user is deleted, all of their posts will also
    # * be deleted.
    posts: Mapped[list[Post]] = relationship(
        back_populates="author", cascade="all, delete-orphan"
    )

    reset_tokens: Mapped[list[PasswordResetToken]] = relationship(
        back_populates="user", cascade="all, delete-orphan"
    )

    # * @propery is used to define a method that can be
    # * accessed like an attribute.

    # * only thing we store in DB is image_file, image_path
    # * is calculated based on image_file
    @property
    def image_path(self) -> str:
        if self.image_file:
            return f"https://{settings.s3_bucket_name}.s3.{settings.s3_region}.amazonaws.com/profile_pics/{self.image_file}"
        return "/static/profile_pics/default.jpg"


class Post(Base):
    __tablename__ = "posts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(100), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False,
        # * Index is set by default only for primary keys
        index=True,
    )
    date_posted: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        # * default is set to the current time when the post is created
        default=lambda: datetime.now(UTC),
    )

    # * When adding a new column to an existing model, use server_default
    # * to set the default value for EXISTING ROWS
    likes: Mapped[int] = mapped_column(Integer, default=0, server_default="0")

    author: Mapped[User] = relationship(back_populates="posts")


class PasswordResetToken(Base):
    __tablename__ = "password_reset_tokens"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    token_hash: Mapped[str] = mapped_column(String(64), unique=True, nullable=False)
    expires_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(UTC),
    )

    user: Mapped[User] = relationship(back_populates="reset_tokens")
