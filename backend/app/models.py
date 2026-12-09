from sqlalchemy import Column, Integer, String, Date, DateTime, Text, DECIMAL, ForeignKey, TIMESTAMP, func
from sqlalchemy.orm import relationship

from .database import Base


class Product(Base):
    __tablename__ = "products"

    product_id = Column(Integer, primary_key=True, index=True)
    product_name = Column(String(100), nullable=False)
    brand = Column(String(100))
    model_number = Column(String(100))
    category = Column(String(50))
    purchase_date = Column(Date)
    warranty_expiry = Column(Date)
    created_at = Column(TIMESTAMP, server_default=func.current_timestamp())

    maintenance_records = relationship(
        "MaintenanceRecord", back_populates="product",
        cascade="all, delete-orphan"
    )
    repair_records = relationship(
        "RepairRecord", back_populates="product",
        cascade="all, delete-orphan"
    )


class MaintenanceRecord(Base):
    __tablename__ = "maintenance_records"

    maintenance_id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.product_id"))
    task_name = Column(String(150), nullable=False)
    maintenance_date = Column(Date)
    next_due_date = Column(Date)
    notes = Column(Text)

    product = relationship("Product", back_populates="maintenance_records")


class RepairRecord(Base):
    __tablename__ = "repair_records"

    repair_id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.product_id"))
    issue_description = Column(Text, nullable=False)
    repair_date = Column(Date)
    repair_cost = Column(DECIMAL(10, 2), default=0.00)
    repair_notes = Column(Text)

    product = relationship("Product", back_populates="repair_records")