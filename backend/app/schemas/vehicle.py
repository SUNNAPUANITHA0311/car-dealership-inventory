from datetime import datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


VehicleStatus = Literal["AVAILABLE", "SOLD", "RESERVED"]


class VehicleCreate(BaseModel):
    make: str = Field(min_length=1, max_length=100)
    model: str = Field(min_length=1, max_length=100)
    year: int = Field(ge=1900, le=2100)
    price: Decimal = Field(
        gt=0,
        max_digits=12,
        decimal_places=2,
    )
    mileage: int = Field(ge=0)
    color: str = Field(min_length=1, max_length=50)
    status: VehicleStatus = "AVAILABLE"


class VehicleUpdate(BaseModel):
    make: str | None = Field(
        default=None,
        min_length=1,
        max_length=100,
    )
    model: str | None = Field(
        default=None,
        min_length=1,
        max_length=100,
    )
    year: int | None = Field(
        default=None,
        ge=1900,
        le=2100,
    )
    price: Decimal | None = Field(
        default=None,
        gt=0,
        max_digits=12,
        decimal_places=2,
    )
    mileage: int | None = Field(
        default=None,
        ge=0,
    )
    color: str | None = Field(
        default=None,
        min_length=1,
        max_length=50,
    )
    status: VehicleStatus | None = None


class VehicleResponse(BaseModel):
    id: int
    make: str
    model: str
    year: int
    price: float
    mileage: int
    color: str
    status: VehicleStatus
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)