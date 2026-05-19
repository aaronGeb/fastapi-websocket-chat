"""Pydantic v2 models for request / response bodies."""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field, field_validator


class RegisterRequest(BaseModel):
    """Request body for /register endpoint."""

    username: str = Field(..., min_length=3, max_length=50, pattern=r"^[a-zA-Z0-9_]+$")
    password: str = Field(..., min_length=6, max_length=128)
    display_name: str = Field(..., min_length=1, max_length=50)

    @field_validator("username")
    def validate_username(cls, value):
        if not value.isalnum():
            raise ValueError("Username must be alphanumeric.")
        return value


class LoginRequest(BaseModel):
    """Request body for /login endpoint."""

    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=6, max_length=128)


class TokenResponse(BaseModel):
    """Response body for /login endpoint."""

    access_token: str
    token_type: str = "bearer"


class UserProfileResponse(BaseModel):
    """Response body for /profile endpoint."""

    id: int
    username: str
    display_name: str
    created_at: datetime


# room
class CreateRoomRequest(BaseModel):
    """Request body for /rooms endpoint."""

    name: str = Field(..., min_length=1, max_length=100)
    description: str = Field(..., max_length=255)
    is_private: bool = False


class RoomPublic(BaseModel):
    """Public room information."""

    id: int
    name: str
    description: str
    is_private: bool
    created_at: datetime
    member_count: int = 0
    model_config = {"from_attributes": True}


class RoomDetail(RoomPublic):
    """Detailed room information, including members."""

    members: list[UserProfileResponse] = []


# message
class MessagePublic(BaseModel):
    """Public message information."""

    id: int
    room_id: int
    author_id: int
    username: str
    display_name: str
    content: str
    created_at: datetime
    model_config = {"from_attributes": True}


# websocket  payloads
class WSIncoming(BaseModel):
    """Incoming WebSocket message payload."""

    type: str
    content: str = ""


class WSOutgoing(BaseModel):
    """Outgoing WebSocket message payload."""

    type: str
    room_id: int | None = None
    message: MessagePublic | None = None
    message: list[MessagePublic] = []
    text: str | None = None
    online_users: list[str] = []
