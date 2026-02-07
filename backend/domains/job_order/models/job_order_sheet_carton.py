from sqlalchemy import Column, Integer, ForeignKey, TIMESTAMP, func, String, Float, Index
from sqlalchemy.orm import relationship
from core.database import Base

class JobOrderSheetCarton(Base):
    __tablename__ = "job_order_sheet_carton"

    id = Column(Integer, primary_key=True, index=True)
    job_order_id = Column(Integer, ForeignKey("job_orders.id", ondelete="CASCADE"), nullable=False)
    sheet_carton_id = Column(Integer, ForeignKey("sheet_carton.id", ondelete="CASCADE"), nullable=False)
    quantity = Column(Integer, nullable=True)  
    number_of_outs = Column(Integer, nullable=True)
    created_at = Column(TIMESTAMP, server_default=func.now(), index=True)  
    updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())
    status = Column(String, nullable=True, index=True)  
    serial_number = Column(String, nullable=True)
    produced_weight = Column(Float, default=0.0)
    total_waste = Column(Float, default=0.0)
    stored_quantity = Column(Float, default=0.0)
    unit_price = Column(Float, default=0.0)
    stored_at = Column(TIMESTAMP)
    shipped_at = Column(TIMESTAMP)

    job_order = relationship("JobOrder", back_populates="sheet_cartons")
    sheet_carton = relationship("SheetCarton", back_populates="job_orders",foreign_keys=[sheet_carton_id])
    flut_rolls = relationship("JobOrderFlutRoll", back_populates="sheet_carton", cascade="all, delete")  
    invoices = relationship("ItemInvoice", back_populates="job_order_sheet_carton")
    qc = relationship("QC", back_populates="job_order_sheet_carton", uselist=False)

    storage = relationship(
        "Storage",
        back_populates="job_order_sheet_carton",
        uselist=False
    )


Index("ix_job_order_sheet_carton_status_created_at", JobOrderSheetCarton.status, JobOrderSheetCarton.created_at)

