from sqlalchemy import TIMESTAMP, Column, Integer, Float, ForeignKey, func, String
from sqlalchemy.orm import relationship
from core.database import Base

class Storage(Base):
    __tablename__ = "storage"

    id = Column(Integer, primary_key=True, index=True)
    weight = Column(Float)
    quantity = Column(Integer)
    item_serial = Column(String)
    job_order_american_box_id = Column(Integer, ForeignKey("job_order_american_box.id"))
    job_order_sheet_carton_id = Column(Integer, ForeignKey("job_order_sheet_carton.id"))
    job_order_rolls_id = Column(Integer, ForeignKey("job_order_rolls.id"))

    created_at = Column(TIMESTAMP, server_default=func.now())

    job_order_american_box = relationship("JobOrderAmericanBox")
    job_order_sheet_carton = relationship("JobOrderSheetCarton")
    job_order_rolls = relationship("JobOrderRolls")

    batches = relationship(
        "StorageBatch",
        back_populates="storage",
        cascade="all, delete-orphan"
    )
    # qc = relationship("QC", uselist=False, back_populates="storage")
