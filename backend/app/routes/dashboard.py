
from datetime import date, timedelta

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from ..database import get_db
from .. import models

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


# 1. Products with warranties expiring within 90 days
@router.get("/warranty-alerts")
def warranty_alerts(db: Session = Depends(get_db)):
    today = date.today()
    limit = today + timedelta(days=90)

    return db.query(models.Product).filter(
        models.Product.warranty_expiry >= today,
        models.Product.warranty_expiry <= limit
    ).all()


# 2. Maintenance tasks that are overdue
@router.get("/overdue-maintenance")
def overdue_maintenance(db: Session = Depends(get_db)):
    results = db.query(
        models.MaintenanceRecord,
        models.Product.product_name,
        models.Product.brand
    ).join(
        models.Product,
        models.MaintenanceRecord.product_id == models.Product.product_id
    ).filter(
        models.MaintenanceRecord.next_due_date < date.today()
    ).all()

    return [
        {
            "maintenance_id": row.MaintenanceRecord.maintenance_id,
            "product_name": row.product_name,
            "brand": row.brand,
            "task_name": row.MaintenanceRecord.task_name,
            "next_due_date": row.MaintenanceRecord.next_due_date,
            "notes": row.MaintenanceRecord.notes
        }
        for row in results
    ]


# 3. Total repair expenditure per product
@router.get("/repair-costs")
def repair_costs(db: Session = Depends(get_db)):
    results = db.query(
        models.Product.product_id,
        models.Product.product_name,
        models.Product.brand,
        func.sum(models.RepairRecord.repair_cost).label("total_repair_cost")
    ).join(
        models.RepairRecord,
        models.Product.product_id == models.RepairRecord.product_id
    ).group_by(
        models.Product.product_id,
        models.Product.product_name,
        models.Product.brand
    ).all()

    return [
        {
            "product_id": row.product_id,
            "product_name": row.product_name,
            "brand": row.brand,
            "total_repair_cost": float(row.total_repair_cost or 0)
        }
        for row in results
    ]
