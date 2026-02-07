from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from domains.supplier.repositories.product_repository import ProductRepository
from domains.supplier.schemas.product import ProductCreate, ProductResponse, ProductUpdate
from domains.supplier.models.product import Product

class ProductService:
    def __init__(self, db: Session):
        self.repo = ProductRepository(db)

    def _shorten(self, text: str) -> str:
        return text[:3].upper() if len(text) > 3 else text.upper()

    def create_product(self, obj_in: ProductCreate) -> Product:
        data = obj_in.dict()

        sku_code = f"{self._shorten(data['material_type'])}-" \
                f"{self._shorten(data['category'])}-" \
                f"{self._shorten(data['degree'])}-" \
                f"{data['gsm']}-" \
                f"{data['roll_width_cm']}"

        existing = self.repo.get_by_sku_code(sku_code)
        if existing:
            raise HTTPException(status_code=400, detail="SKU code already exists for this product")

        data["sku_code"] = sku_code
        product = self.repo.create(data)

        return product


    def get_by_sku_code(self, sku_code: str) -> Optional[Product]:
        return self.repo.get_by_sku_code(sku_code)
    
    def get(self, id: int) -> Optional[Product]:
        return self.repo.get(id)
    

    def get_all(self) -> List[Product]:
        return self.repo.get_all()

    def create(self, obj_in: ProductCreate) -> Product:
        return self.repo.create(obj_in.dict())

    def update(self, id: int, obj_in: ProductUpdate) -> Optional[Product]:
        return self.repo.update(id, obj_in.dict(exclude_unset=True))

    def delete(self, id: int) -> bool:
        return self.repo.delete(id)
