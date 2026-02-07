from sqlalchemy import Column, BigInteger, Text, TIMESTAMP, ForeignKey, UniqueConstraint, func, Numeric, CHAR,String
from sqlalchemy.orm import relationship
from core.database import Base

class SupplierProduct(Base):
    __tablename__ = "supplier_product"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    supplier_currency_account_id = Column(BigInteger, ForeignKey("supplier_currency_account.id", ondelete="CASCADE"))
    supplier_id = Column(BigInteger, ForeignKey("supplier.id", ondelete="CASCADE"))
    product_id = Column(BigInteger, ForeignKey("product.id", ondelete="RESTRICT"))
    supplier_sku_code = Column(Text)
    ton_price = Column(Numeric(18, 6), nullable=False)
    price_currency = Column(CHAR(50), nullable=False)
    last_price_updated_by = Column(BigInteger)
    last_price_updated_at = Column(TIMESTAMP(timezone=True), server_default=func.now())
    product = relationship(
        "Product",
        back_populates="supplier_products",
        overlaps="supplier_products"
    )    
    purchase_orders = relationship("PurchaseOrder", back_populates="supplier_product")
    __table_args__ = (
        UniqueConstraint("supplier_currency_account_id", "product_id", name="uq_supplier_account_product"),
    )