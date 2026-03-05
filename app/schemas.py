from datetime import datetime
from pydantic import BaseModel, Field, field_validator


def _check_lat(v: float) -> float:
    if not -90 <= v <= 90:
        raise ValueError("latitude must be between -90 and 90")
    return v


def _check_lon(v: float) -> float:
    if not -180 <= v <= 180:
        raise ValueError("longitude must be between -180 and 180")
    return v


# base fields shared by create + response
class AddressBase(BaseModel):
    label: str = Field(..., min_length=1, max_length=255)
    street: str = Field(..., min_length=1, max_length=255)
    city: str = Field(..., min_length=1, max_length=100)
    state: str | None = Field(None, max_length=100)
    postal_code: str | None = Field(None, max_length=20)
    country: str = Field(..., min_length=1, max_length=100)
    latitude: float
    longitude: float

    model_config = {"extra": "forbid"}  # reject unknown fields

    _lat = field_validator("latitude")(_check_lat)
    _lon = field_validator("longitude")(_check_lon)


class AddressCreate(AddressBase):
    pass


# all optional so we can patch partially
class AddressUpdate(BaseModel):
    label: str | None = Field(None, min_length=1, max_length=255)
    street: str | None = Field(None, min_length=1, max_length=255)
    city: str | None = Field(None, min_length=1, max_length=100)
    state: str | None = Field(None, max_length=100)
    postal_code: str | None = Field(None, max_length=20)
    country: str | None = Field(None, min_length=1, max_length=100)
    latitude: float | None = None
    longitude: float | None = None

    model_config = {"extra": "forbid"}

    @field_validator("latitude")
    @classmethod
    def _lat(cls, v):
        if v is not None:
            _check_lat(v)
        return v

    @field_validator("longitude")
    @classmethod
    def _lon(cls, v):
        if v is not None:
            _check_lon(v)
        return v


class AddressResponse(AddressBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}  # so we can do AddressResponse.model_validate(orm_obj)
