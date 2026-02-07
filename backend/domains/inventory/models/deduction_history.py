from sqlalchemy import Column, Integer, String, ForeignKey, Float, TIMESTAMP, func
from sqlalchemy.orm import relationship
from core.database import Base


class DeductionHistory(Base):
    __tablename__ = "deduction_history"

    id = Column(Integer, primary_key=True, index=True)
    tape_id = Column(Integer, ForeignKey("tape.id", ondelete="CASCADE"))
    deducted_weight = Column(Float, default=0.0)
    deducted_length = Column(Float, default=0.0)
    created_at = Column(TIMESTAMP, server_default=func.now())
    deducted_by = Column(String(100))


    tape = relationship("Tape", back_populates="deduction_histories")
