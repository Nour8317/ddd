from sqlalchemy import Column, ForeignKey, Integer, String, Float, Text, DateTime, func
from sqlalchemy.orm import relationship
from core.database import Base

class Rolls(Base):
    __tablename__ = "rolls"

    id = Column(Integer, primary_key=True)
    client_id = Column(Integer, ForeignKey("client_account.id"))
    client = relationship("ClientAccount", back_populates="rolls")
    gsm = Column(Float)
    roll_width = Column(Float)
    design = Column(String(255))
    notes = Column(Text)
    polygon_type = Column(String(100))
    polygon_category = Column(String(100))
    total_weight = Column(Float)
    expected_weight = Column(Float)
    ton_price = Column(Float)
    waste_weight = Column(Float)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    cost = Column(Float)         
    currency = Column(String(10))
    item_name = Column(String(255))
    accounting_currency_account_id = Column(Integer, ForeignKey("currency_account.id"))
    # form = Column(String(255))
    form_id = Column(Integer, ForeignKey("form.id"))
    
    form = relationship("Form", back_populates="rolls") 
    flutes = relationship("Flut", back_populates="roll")
    order_steps = relationship("OrderStep", back_populates="roll")
    job_orders = relationship("JobOrderRolls", back_populates="roll", cascade="all, delete")
    orders = relationship("OrderPortal", back_populates="rolls")
    currency_account = relationship("CurrencyAccount")