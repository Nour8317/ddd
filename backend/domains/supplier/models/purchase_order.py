from sqlalchemy import Column, Integer, Text, ForeignKey, Numeric, Date, String, TIMESTAMP, BigInteger
from sqlalchemy.sql import func
from core.database import Base
from sqlalchemy.orm import relationship

class PurchaseOrder(Base):
    __tablename__ = "purchase_order"

    id = Column(Integer, primary_key=True, index=True)
    po_number = Column(Text, unique=True, nullable=True)
    supplier_currency_account_id = Column(BigInteger, ForeignKey("supplier_currency_account.id"))
    supplier_id = Column(BigInteger, ForeignKey("supplier.id"))
    status = Column(Text)
    total_amount = Column(Numeric(18, 6), default=0)
    currency = Column(String(10))
    created_by = Column(BigInteger)
    supplier_product_id = Column(BigInteger, ForeignKey("supplier_product.id"))
    product_id = Column(BigInteger, ForeignKey("product.id"))
    description = Column(Text)
    unit = Column(Text)
    quantity = Column(Numeric(18, 6), nullable=False)
    weight_in_tons = Column(Numeric(18, 6), nullable=False)
    expected_delivery_date = Column(Date)
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())
    updated_at = Column(TIMESTAMP(timezone=True), server_default=func.now(), onupdate=func.now())

    paper_rolls = relationship("PaperRoll", back_populates="purchase_order")
    supplier_product = relationship("SupplierProduct", back_populates="purchase_orders")
    product = relationship("Product")
    supplier = relationship("Supplier")
    goods_received_notes = relationship("GoodsReceivedNote", back_populates="purchase_order")
