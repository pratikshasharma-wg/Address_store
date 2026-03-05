import logging
import math
from sqlalchemy.orm import Session

from app.models import Address
from app.schemas import AddressCreate, AddressUpdate

log = logging.getLogger(__name__)

EARTH_RADIUS_KM = 6371.0  # haversine


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Distance in km between two lat/lon points."""
    lat1, lon1, lat2, lon2 = map(math.radians, (lat1, lon1, lat2, lon2))
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    c = 2 * math.asin(math.sqrt(a))
    return EARTH_RADIUS_KM * c


def create_address(db: Session, data: AddressCreate) -> Address:
    address = Address(
        label=data.label,
        street=data.street,
        city=data.city,
        state=data.state,
        postal_code=data.postal_code,
        country=data.country,
        latitude=data.latitude,
        longitude=data.longitude,
    )
    db.add(address)
    db.commit()
    db.refresh(address)
    log.info("Created address id=%s label=%s", address.id, address.label)
    return address


def get_address(db: Session, address_id: int) -> Address | None:
    return db.query(Address).filter(Address.id == address_id).first()


def get_all_addresses(db: Session) -> list[Address]:
    return db.query(Address).all()


def update_address(db: Session, address_id: int, data: AddressUpdate) -> Address | None:
    address = get_address(db, address_id)
    if not address:
        return None
    # only update fields that were actually sent
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(address, key, value)
    db.commit()
    db.refresh(address)
    log.info("Updated address id=%s", address_id)
    return address


def delete_address(db: Session, address_id: int) -> bool:
    address = get_address(db, address_id)
    if not address:
        return False
    db.delete(address)
    db.commit()
    log.info("Deleted address id=%s", address_id)
    return True


def get_addresses_within_distance(
    db: Session,
    latitude: float,
    longitude: float,
    distance_km: float,
) -> list[Address]:
    # load all and filter by distance (fine for small datasets, could use raw sql later)
    all_addr = get_all_addresses(db)
    out = []
    for addr in all_addr:
        d = haversine_km(latitude, longitude, addr.latitude, addr.longitude)
        if d <= distance_km:
            out.append(addr)
    log.info("within-distance: %s results for (%.4f, %.4f) < %.2f km", len(out), latitude, longitude, distance_km)
    return out
