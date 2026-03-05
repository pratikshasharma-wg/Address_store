from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import AddressCreate, AddressUpdate, AddressResponse
from app import services

router = APIRouter(prefix="/addresses", tags=["addresses"])


@router.post("/", response_model=AddressResponse)
def create_address(data: AddressCreate, db: Session = Depends(get_db)):
    return services.create_address(db, data)


@router.get("/", response_model=list[AddressResponse])
def list_addresses(db: Session = Depends(get_db)):
    return services.get_all_addresses(db)


# has to be above get /{address_id} or fastapi will treat "within-distance" as an id
@router.get("/within-distance", response_model=list[AddressResponse])
def addresses_within_distance(
    latitude: float = Query(...),
    longitude: float = Query(...),
    distance_km: float = Query(..., gt=0),
    db: Session = Depends(get_db),
):
    return services.get_addresses_within_distance(db, latitude, longitude, distance_km)


@router.get("/{address_id}", response_model=AddressResponse)
def get_address(address_id: int, db: Session = Depends(get_db)):
    address = services.get_address(db, address_id)
    if not address:
        raise HTTPException(404, "Address not found")
    return address


@router.patch("/{address_id}", response_model=AddressResponse)
def update_address(address_id: int, data: AddressUpdate, db: Session = Depends(get_db)):
    address = services.update_address(db, address_id, data)
    if not address:
        raise HTTPException(404, "Address not found")
    return address


@router.delete("/{address_id}", status_code=204)
def delete_address(address_id: int, db: Session = Depends(get_db)):
    if not services.delete_address(db, address_id):
        raise HTTPException(404, "Address not found")
