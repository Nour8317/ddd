from sqlalchemy import TIMESTAMP, Column, ForeignKey, Integer, String
from core.database import Base
from sqlalchemy.orm import relationship

class InvoiceFile(Base):
    __tablename__ = "invoice_file"

    id = Column(Integer, primary_key=True, index=True)
    invoice_id = Column(Integer, ForeignKey("invoice.id"), nullable=False)
    file_path = Column(String, nullable=True, default=None)
    uploaded_at = Column(TIMESTAMP, nullable=False)

    invoice = relationship("Invoice", back_populates="files")