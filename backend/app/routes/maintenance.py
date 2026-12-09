
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from .. import models

router = APIRouter(prefix="/maintenance", tags=["Maintenance"])


@router.post("/")
def add_maintenance(data: dict, db: Session = Depends(get_db)):
    product = db.query(models.Product).filter(
        models.Product.product_id == data.get("product_id")
    ).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    record = models.MaintenanceRecord(**data)
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


@router.get("/")
def get_maintenance(db: Session = Depends(get_db)):
    return db.query(models.MaintenanceRecord).all()


@router.get("/{record_id}")
def get_maintenance_by_id(record_id: int, db: Session = Depends(get_db)):
    record = db.query(models.MaintenanceRecord).filter(
        models.MaintenanceRecord.maintenance_id == record_id
    ).first()

    if not record:
        raise HTTPException(status_code=404, detail="Record not found")

    return record


@router.put("/{record_id}")
def update_maintenance(record_id: int, data: dict, db: Session = Depends(get_db)):
    record = db.query(models.MaintenanceRecord).filter(
        models.MaintenanceRecord.maintenance_id == record_id
    ).first()

    if not record:
        raise HTTPException(status_code=404, detail="Record not found")

    for key, value in data.items():
        if key in {"product_id", "task_name", "maintenance_date", "next_due_date", "notes"}:
            setattr(record, key, value)

    db.commit()
    db.refresh(record)
    return record


@router.delete("/{record_id}")
def delete_maintenance(record_id: int, db: Session = Depends(get_db)):
    record = db.query(models.MaintenanceRecord).filter(
        models.MaintenanceRecord.maintenance_id == record_id
    ).first()

    if not record:
        raise HTTPException(status_code=404, detail="Record not found")

    db.delete(record)
    db.commit()
    return {"message": "Maintenance record deleted"}
