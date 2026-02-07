from sqlalchemy import Column, BigInteger, Text, TIMESTAMP, UniqueConstraint, func
from core.database import Base
from sqlalchemy.orm import relationship

class Supplier(Base):
    __tablename__ = "supplier"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    code = Column(Text, unique=True, nullable=True)
    supplier_name = Column(Text, nullable=True)
    contact_name = Column(Text)
    contact_email = Column(Text)
    phone = Column(Text)
    address = Column(Text)
    tax_id = Column(Text)
    type = Column(Text)
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())
    updated_at = Column(TIMESTAMP(timezone=True), server_default=func.now())

    adhesives = relationship("AdhesivesGlue", back_populates="supplier")
    inks_and_solvents = relationship("InksandSolvents", back_populates="supplier")
    chemicals = relationship("Chemicals", back_populates="supplier")
    stitching_materials = relationship("StitchingMaterial", back_populates="supplier")
    packaging_items = relationship("Packaging", back_populates="supplier")

    supplier_currency_accounts = relationship("SupplierCurrencyAccount", back_populates="supplier")
    supplier_components = relationship("SupplierComponent", back_populates="supplier")
    purchase_orders = relationship("ComponentPurchaseOrder", back_populates="supplier")
    component_invoices = relationship("ComponentInvoice", back_populates="supplier")
    component_payments = relationship("ComponentPayment", back_populates="supplier")
    tapes = relationship("Tape", back_populates="supplier")
    po = relationship("PurchaseOrder", back_populates="supplier")
    __table_args__ = (
        UniqueConstraint('supplier_name', 'type', name='uq_supplier_name_type'),
    )
    invoices = relationship("Invoice", back_populates="supplier")
    