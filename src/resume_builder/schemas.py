from datetime import date
from pydantic import BaseModel, EmailStr, Field, ConfigDict


# ---------- User ----------
class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=100)


class UserRead(BaseModel):
    id: int
    email: EmailStr
    is_active: bool

    model_config = ConfigDict(from_attributes=True)


# ---------- Auth ----------
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


# ---------- Experience ----------
class ExperienceBase(BaseModel):
    company: str = Field(..., min_length=1, max_length=200)
    role: str = Field(..., min_length=1, max_length=200)
    start_date: date
    end_date: date | None = None
    description: str | None = Field(None, max_length=2000)
    tracks: str = Field("qa", pattern="^(qa|cnc|general)$")


class ExperienceCreate(ExperienceBase):
    pass


class ExperienceUpdate(BaseModel):
    company: str | None = Field(None, min_length=1, max_length=200)
    role: str | None = Field(None, min_length=1, max_length=200)
    start_date: date | None = None
    end_date: date | None = None
    description: str | None = Field(None, max_length=2000)
    tracks: str | None = Field(None, pattern="^(qa|cnc|general)$")


class ExperienceRead(ExperienceBase):
    id: int
    owner_id: int

    model_config = ConfigDict(from_attributes=True)