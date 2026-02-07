from sqlalchemy.orm import Session
from fastapi import HTTPException
from typing import List, Optional
from domains.supplier.repositories.component_repository import ComponentRepository
from domains.supplier.schemas.component import ComponentCreate
from domains.supplier.models.component import Component


class ComponentService:
    def __init__(self, db: Session):
        self.repo = ComponentRepository(db)
        self.db = db

    def _shorten(self, text: str) -> str:
        return text[:3].upper() if len(text) > 3 else text.upper()
    
    def create(self, obj_in: ComponentCreate) -> Component:
         return self.repo.create(obj_in.dict())
    
    def create_component(self, obj_in: ComponentCreate) -> Component:

        variant_map = {
            "Inks": ["color", "color_code"],
            "Solvents": ["color", "color_code"],
            "Packaging": ["dimensions"],
            "Stitching Material": [],
            "Chemicals": [],
            "Adhesives Glue": [],
        }
        data = obj_in.dict()



        material_name = data.get("material_name")
        variant_fields = variant_map.get(material_name, [])
        variant_parts = [
            self._shorten(str(data.get(field, "")))
            for field in variant_fields
            if data.get(field)
        ]

        variant_part = "-".join(variant_parts)

        sku_code = (
            f"{self._shorten(material_name)}-"
            f"{self._shorten(data.get('material_type', ''))}"
            + (f"-{variant_part}" if variant_part else "")
        )
        exist = self.repo.get_by_sku_code(sku_code)
        if exist:
            raise HTTPException(status_code=400, detail = "this sku already exist!")
        component = self.repo.create({**data, "sku_code": None})
        self.repo.update(component.id, {"sku_code": sku_code})
        component.sku_code = sku_code

        return component


    
    def create_tapes(self, obj_in: ComponentCreate) -> Component:
        data = obj_in.dict()
        # component = self.repo.create(data)
        component = self.repo.create({**data, "sku_code": None})
        sku_code = (
            # f"{self._shorten(data['category_type'])}-"
            # f"{self._shorten(data['material_type'])}-"
            f"{data['code']}-"
            f"{data['width']}-"
            f"{data['thickness']}"
            # f"{component.id}"
        )
        component.sku_code = sku_code
        self.repo.update(component.id, {"sku_code": sku_code})
        
        return component

    def get_by_sku_code(self, sku_code: str) -> Optional[Component]:
        return self.repo.get_by_sku_code(sku_code)

    def update(self, id: int, obj_in: ComponentCreate) -> Optional[Component]:
        component = self.repo.get(id)
        if not component:
            raise HTTPException(status_code=404, detail="Component not found")
        return self.repo.update(id, obj_in.dict(exclude_unset=True))

    def get(self, id: int) -> Optional[Component]:
        return self.repo.get(id)

    def get_all(self) -> List[Component]:
        return self.repo.get_all()

    def delete(self, id: int) -> bool:
        return self.repo.delete(id)

    def get_tapes(self):
        tapes = self.db.query(Component).filter(Component.category_type == "Tapes").all()
        if tapes:
            return tapes
        return []