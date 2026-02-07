from sqlalchemy import Column, BigInteger, Text, Numeric, ForeignKey, Integer, TIMESTAMP, text
from sqlalchemy.orm import relationship
from core.database import Base

class GoodsReceivedNote(Base):
    __tablename__ = "goods_received_notes"

    id = Column(BigInteger, primary_key=True, index=True)
    grn_number = Column(Text, unique=True, index=True)
    purchase_order_id = Column(BigInteger, ForeignKey("purchase_order.id", ondelete="CASCADE"))
    component_purchase_order_id = Column(BigInteger, ForeignKey("component_purchase_order.id", ondelete="CASCADE"))
    product_id = Column(BigInteger, ForeignKey("product.id", ondelete="CASCADE"))
    notes = Column(Text, nullable=True)
    status = Column(Text, server_default=text("'Received'"))
    supplier_weight_tons = Column(Numeric(18, 6))
    received_weight_tons = Column(Numeric(18, 6))
    received_quantity = Column(Integer, nullable=True)
    batch_no = Column(BigInteger, ForeignKey("raw_material.id", ondelete="CASCADE"))
    received_by = Column(BigInteger)
    received_at = Column(TIMESTAMP(timezone=True), server_default=text("now()"))

    tapes = relationship("Tape", back_populates="grn")
    purchase_order = relationship("PurchaseOrder", backref="grns")
    component_purchase_order = relationship("ComponentPurchaseOrder", backref="grns")
    product = relationship("Product", backref="grns")
    batch = relationship("RawMaterial", backref="grns")
