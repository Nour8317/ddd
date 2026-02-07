from datetime import datetime
from pydantic import Json
from sqlalchemy.orm import relationship
from core.database import Base
from sqlalchemy import TIMESTAMP, Column, ForeignKey, String, Text, Integer, func
from sqlalchemy.dialects.postgresql import JSONB

class PaymentMethodAttributes(Base):
    __tablename__ = "payment_method_attributes"
    
    id = Column(Integer, primary_key=True, index=True)
    payment_method_id = Column(Integer, ForeignKey("payment_methods.id"))
    method_attributes = Column(JSONB)
    created_at = Column(TIMESTAMP,
        nullable=False,
        server_default=func.now(),
        default=datetime.utcnow)