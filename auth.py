from datetime import datetime, timedelta, UTC

import jwt
from fastapi.security import OAuth2PasswordBearer
from pwdlib import PasswordHash

from config import settings

# * recommended() returns a password hasher with the
# * recommended settings for security and performance.
password_hash = PasswordHash.recommended()

# * tokenUrl is the URL where the client can get a token.
# * Used by the frontend to know where to send the login
# * request to get a token.

# * Used for DI in routes
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/users/token")


def hash_password(password: str) -> str:
    return password_hash.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return password_hash.verify(plain_password, hashed_password)


"""
JWT structure:

HEADER.PAYLOAD.SIGNATURE

HEADER: contains metadata about the token, such as the signing algorithm used.
PAYLOAD: contains the claims, which are statements about an entity (typically, 
   the user) and additional data. Common claims include "sub" (subject, 
   usually the user id) and "exp" (expiration time).
SIGNATURE: signing of header and payload using secret key and algorithm"""


def create_access_token(data: dict, expires_delta: timedelta | None = None) -> str:
    """Create a JWT access token."""
    to_encode = data.copy()

    if expires_delta:
        expire = datetime.now(UTC) + expires_delta
    else:
        expire = datetime.now(UTC) + timedelta(
            minutes=settings.access_token_expire_minutes,
        )

    to_encode.update({"exp": expire})

    # * jwt.encode() takes the data to encode, the secret key, and the algorithm to use.
    # * Provides header.payload.signature as output.
    encoded_jwt = jwt.encode(
        to_encode,
        settings.secret_key.get_secret_value(),
        algorithm=settings.algorithm,
    )

    return encoded_jwt


def verify_access_token(token: str) -> str | None:
    """Verify a JWT access token and return the subject (user id) if valid."""
    try:
        payload = jwt.decode(
            token,
            settings.secret_key.get_secret_value(),
            algorithms=[settings.algorithm],
            options={"require": ["exp", "sub"]},
        )
    except jwt.InvalidTokenError:
        return None
    else:
        return payload.get("sub")
