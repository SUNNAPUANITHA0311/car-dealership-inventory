from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db, require_roles
from app.models.user import User
from app.models.vehicle import Vehicle
from app.schemas.vehicle import VehicleCreate, VehicleResponse
from app.services.vehicle_service import create_vehicle


router = APIRouter(
    prefix="/api/vehicles",
    tags=["Vehicles"],
)


# =========================================================
# CREATE VEHICLE
# ADMIN + DEALER
# =========================================================

@router.post(
    "",
    response_model=VehicleResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_vehicle_endpoint(
    data: VehicleCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles("ADMIN", "DEALER")
    ),
):
    return create_vehicle(db, data)


# =========================================================
# GET ALL VEHICLES
# USER + DEALER + ADMIN
# =========================================================

@router.get(
    "",
    response_model=list[VehicleResponse],
)
def get_vehicles(
    make: str | None = None,
    min_price: float | None = None,
    max_price: float | None = None,
    status: str | None = None,
    min_year: int | None = None,
    max_year: int | None = None,
    sort_by: str = "id",
    sort_order: str = "asc",
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    query = db.query(Vehicle)

    if make:
        query = query.filter(Vehicle.make == make)

    if min_price is not None:
        query = query.filter(Vehicle.price >= min_price)

    if max_price is not None:
        query = query.filter(Vehicle.price <= max_price)

    if status:
        query = query.filter(Vehicle.status == status)

    if min_year is not None:
        query = query.filter(Vehicle.year >= min_year)

    if max_year is not None:
        query = query.filter(Vehicle.year <= max_year)

    allowed_sort_fields = {
        "id": Vehicle.id,
        "price": Vehicle.price,
        "year": Vehicle.year,
        "mileage": Vehicle.mileage,
    }

    sort_column = allowed_sort_fields.get(
        sort_by,
        Vehicle.id,
    )

    if sort_order.lower() == "desc":
        query = query.order_by(sort_column.desc())
    else:
        query = query.order_by(sort_column.asc())

    offset = (page - 1) * limit

    return query.offset(offset).limit(limit).all()


# =========================================================
# GET VEHICLE BY ID
# USER + DEALER + ADMIN
# =========================================================

@router.get(
    "/{vehicle_id}",
    response_model=VehicleResponse,
)
def get_vehicle(
    vehicle_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    vehicle = (
        db.query(Vehicle)
        .filter(Vehicle.id == vehicle_id)
        .first()
    )

    if vehicle is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vehicle not found",
        )

    return vehicle


# =========================================================
# UPDATE VEHICLE
# ADMIN + DEALER
# =========================================================

@router.put(
    "/{vehicle_id}",
    response_model=VehicleResponse,
)
def update_vehicle(
    vehicle_id: int,
    data: VehicleCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles("ADMIN", "DEALER")
    ),
):
    vehicle = (
        db.query(Vehicle)
        .filter(Vehicle.id == vehicle_id)
        .first()
    )

    if vehicle is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vehicle not found",
        )

    vehicle.make = data.make
    vehicle.model = data.model
    vehicle.year = data.year
    vehicle.price = data.price
    vehicle.mileage = data.mileage
    vehicle.color = data.color
    vehicle.status = data.status

    db.commit()
    db.refresh(vehicle)

    return vehicle


# =========================================================
# DELETE VEHICLE
# ADMIN + DEALER
# =========================================================

@router.delete(
    "/{vehicle_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_vehicle(
    vehicle_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles("ADMIN", "DEALER")
    ),
):
    vehicle = (
        db.query(Vehicle)
        .filter(Vehicle.id == vehicle_id)
        .first()
    )

    if vehicle is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vehicle not found",
        )

    db.delete(vehicle)
    db.commit()

    return None