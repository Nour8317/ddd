from core.database import Base
from sqlalchemy import Column, Integer, Float, Text, ForeignKey, String, JSON
from sqlalchemy.sql import func
from sqlalchemy import Column, DateTime, func

class FinalItemInvoice(Base):
    __tablename__ = "final_item_invoice"

    id = Column(Integer, primary_key=True, index=True)
    total_amount = Column(Float, nullable=False)
    tax_percentage = Column(Float)
    discount_percentage = Column(Float)

    currency_account_id = Column(Integer, ForeignKey("currency_account.id"))
    client_id = Column(Integer, ForeignKey("client_account.id"))

    unit_price = Column(Float, nullable=False)
    item_name = Column(String)
    final_quantity = Column(Integer, nullable=False)
    user_id = Column(Integer, ForeignKey("employee.id"))
    amount_paid = Column(Float, default=0.0)
    additional_attributes = Column(JSON)
    job_order_american_box_id = Column(Integer, ForeignKey("job_order_american_box.id"))
    job_order_sheet_carton_id = Column(Integer, ForeignKey("job_order_sheet_carton.id"))
    job_order_rolls_id = Column(Integer, ForeignKey("job_order_rolls.id"))

    item_serial_number = Column(Text)
    file = Column(String, nullable=True)
    status = Column(String, default="UNPAID")
    invoice_number = Column(String, unique=True)
    # payments = relationship("Payment", back_populates="invoice")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
