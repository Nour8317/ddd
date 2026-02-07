from sqlalchemy import Column, ForeignKey, Integer, String, Float, Text, DateTime, func
from sqlalchemy.orm import relationship
from core.database import Base

class SheetCarton(Base):
    __tablename__ = "sheet_carton"

    id = Column(Integer, primary_key=True)
    client_id = Column(Integer, ForeignKey("client_account.id"))
    gsm = Column(Float)
    polygon_type = Column(String(100))
    polygon_category = Column(String(100))
    design = Column(String(255))
    notes = Column(Text)
    sheet_length = Column(Float)
    sheet_width = Column(Float)
    total_weight = Column(Float)
    expected_weight = Column(Float)
    ton_price = Column(Float)
    rolls_weight = Column(Float)
    waste_weight = Column(Float)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    cost = Column(Float)        
    currency = Column(String(10))
    form_id = Column(Integer, ForeignKey("form.id"))
    item_name = Column(String(255))
    accounting_currency_account_id = Column(Integer, ForeignKey("currency_account.id"))

    client = relationship("ClientAccount", back_populates="sheet_cartons")
    form = relationship("Form", back_populates="sheet_cartons")  
    flutes = relationship("Flut", back_populates="sheet_carton")
    order_steps = relationship("OrderStep", back_populates="sheet_carton")
    orders = relationship("OrderPortal", back_populates="sheet_carton")
    job_orders = relationship(
        "JobOrderSheetCarton",
        back_populates="sheet_carton",
        cascade="all, delete",
        foreign_keys="[JobOrderSheetCarton.sheet_carton_id]"
    )

    currency_account = relationship("CurrencyAccount")
