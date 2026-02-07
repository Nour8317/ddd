from sqlalchemy import Column, BigInteger, Integer, Text, TIMESTAMP, func, Double
from core.database import Base
from sqlalchemy.orm import relationship
class Product(Base):
    __tablename__ = "product"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    sku_code = Column(Text, unique=True, nullable=False)
    material_type = Column(Text, nullable=False)
    degree = Column(Text, nullable=False)
    gsm = Column(Integer)
    roll_width_cm = Column(Integer)
    category = Column(Text)
    base_unit = Column(Text, default="TON")
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())

    supplier_products = relationship(
        "SupplierProduct",
        back_populates="product",
        overlaps="product"
    )