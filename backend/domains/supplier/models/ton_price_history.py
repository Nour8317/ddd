from sqlalchemy import Column, BigInteger, Text, TIMESTAMP, ForeignKey, Numeric, CHAR, func
from core.database import Base

class TonPriceHistory(Base):
    __tablename__ = "ton_price_history"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    supplier_product_id = Column(BigInteger, ForeignKey("supplier_product.id", ondelete="SET NULL"))
    ton_price = Column(Numeric(18, 6), nullable=False)
    currency = Column(CHAR(50), nullable=False)
    changed_by = Column(BigInteger)
    changed_at = Column(TIMESTAMP(timezone=True), server_default=func.now())
    reason = Column(Text)
