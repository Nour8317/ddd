from datetime import datetime
from pydantic import BaseModel
from typing import Optional, List

class InvoiceFileBase(BaseModel):
    invoice_id: int
    file_path: str

class InvoiceFileCreate(InvoiceFileBase):
    pass

class InvoiceFileRead(InvoiceFileBase):
    id: int
    uploaded_at: datetime

    class Config:
        from_attributes = True

class InvoiceWithFiles(BaseModel):
    id: int
    invoice_number: str
    supplier_id: int
    amount: float
    currency: str
    status: str
    invoice_date: Optional[datetime]
    files: List[InvoiceFileRead] = [] 

    class Config:
        from_attributes = True