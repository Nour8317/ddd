from sqlalchemy import Column, Float, ForeignKey, Integer, String, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from core.database import Base


class Tape(Base):
    __tablename__ = "tape"
    id = Column(Integer, primary_key=True, index=True)
    item = Column(String, nullable= True)
    code = Column(String, nullable= True)
    width = Column(Float, nullable= True)
    thickness = Column(Float, nullable=True)  # Changed from String to Float
    length = Column(Float, nullable= True)
    gross_weight = Column(Float, nullable= True)
    roll_number = Column(String, nullable= True)
    serial_number = Column(String, nullable=True, unique=True, index=True)
    status = Column(String, nullable=True, default="available")
    po_id = Column(Integer, ForeignKey("component_purchase_order.id"), nullable=True)
    summary_id = Column(Integer, ForeignKey("tape_summary.id"), nullable=True)
    grn_id = Column(Integer, ForeignKey("goods_received_notes.id"), nullable=True)

    grn = relationship("GoodsReceivedNote", back_populates="tapes")
    supplier_currency_account_id = Column(
        Integer, 
        ForeignKey("supplier_currency_account.id"),  
        nullable=True
    )
    supplier_id = Column(
        Integer, 
        ForeignKey("supplier.id"),  
        nullable=True
    )
    supplier = relationship("Supplier", back_populates="tapes")
    supplier_currency_account = relationship("SupplierCurrencyAccount", back_populates="tapes")
    deduction_histories = relationship("DeductionHistory", back_populates="tape", cascade="all, delete-orphan")