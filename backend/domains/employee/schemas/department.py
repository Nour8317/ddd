from pydantic import BaseModel, validator
from typing import List


AVAILABLE_RESOURCES = [
    "inventory",
    "form inventory",
    "job order",
    "payment",
    "invoice",
    "supplier",
    "customer",
    "orders",
    "activate job order",
    "required orders",
    "storage",
    "QC",
    "client account",
    "payment methods",
]



class DepartmentBase(BaseModel):
    name: str

class DepartmentCreate(DepartmentBase):
    resource_names: List[str]

    @validator("resource_names", each_item=True)
    def validate_resource(cls, v):
        if v not in AVAILABLE_RESOURCES:
            raise ValueError(f"Invalid resource: {v}")
        return v

class DepartmentOut(BaseModel):
    id: int
    name: str
    resource_names: List[str] = []
    no_of_managers: int | None = 0
    manager_names: List[str] = []

    class Config:
        from_attributes = True
