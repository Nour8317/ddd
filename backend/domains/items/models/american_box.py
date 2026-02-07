from sqlalchemy import Column, ForeignKey, Integer, String, Float, Text, DateTime, func
from sqlalchemy.orm import relationship
from core.database import Base

class AmericanBox(Base):
    __tablename__ = "american_box"

    id = Column(Integer, primary_key=True)
    gsm = Column(Float)
    carton_length = Column(Float)
    carton_width = Column(Float)
    carton_height = Column(Float)
    tounge_dimension = Column(Float)
    glue_type = Column(String(100))
    design = Column(String(255))
    polygon_type = Column(String(100))
    polygon_category = Column(String(100))
    notes = Column(Text)
    sheet_length = Column(Float)
    sheet_width = Column(Float)
    flap_dimension = Column(Float)
    piece_weight = Column(Float)
    total_weight = Column(Float)
    expected_weight = Column(Float)
    ton_price = Column(Float)
    total_length = Column(Float)
    rolls_weight = Column(Float)
    waste_weight = Column(Float)
    cost = Column(Float)        
    currency = Column(String(10))
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    form_id = Column(Integer, ForeignKey("form.id"))
    client_id = Column(Integer, ForeignKey("client_account.id"))
    item_name = Column(String(255))
    accounting_currency_account_id = Column(Integer, ForeignKey("currency_account.id"))
    
    client = relationship("ClientAccount", back_populates="american_boxes")
    form = relationship("Form", back_populates="american_boxes")
    flutes = relationship("Flut", back_populates="american_box", cascade="all, delete-orphan")
    order_steps = relationship("OrderStep", back_populates="american_box") 
    orders = relationship("OrderPortal", back_populates="american_box")
    # american_box = relationship("AmericanBox", back_populates="job_orders")
    job_orders = relationship(
        "JobOrderAmericanBox",
        back_populates="american_box",
        cascade="all, delete",
        foreign_keys="[JobOrderAmericanBox.american_box_id]"
    )
    currency_account = relationship("CurrencyAccount")