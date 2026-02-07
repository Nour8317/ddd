from typing import List
from fastapi import HTTPException
from sqlalchemy.orm import Session
from domains.supplier.models.purchase_order import PurchaseOrder
from domains.supplier.models.supplier_currency_account import SupplierCurrencyAccount
from domains.inventory.repositories.raw_material_repository import RawMaterialRepository
from domains.inventory.schemas.raw_material import RawMaterialCreate, RawMaterialOut
from domains.inventory.models.raw_materials import RawMaterial
from datetime import datetime
from domains.inventory.models.raw_materials import RawMaterial
from domains.inventory.models.paper_roll import PaperRoll
from domains.inventory.models.raw_materials_summary import RawMaterialsSummary
from domains.inventory.schemas.paper_roll import PaperRollOut
from domains.supplier.schemas.supplier import SupplierOut

CATEGORY_MAP = {"Imported": "I", "Local": "L", "imported": "I", "local": "L"}

class RawMaterialService:
    def __init__(self, db: Session):
        self.repo = RawMaterialRepository(db)
        self.db = db

    def create_raw_material(self, data: RawMaterialCreate):
        if data.category not in CATEGORY_MAP:
            raise ValueError("Invalid category")

        if data.weights and len(data.weights) != data.quantity:
            raise ValueError("Quantity and weights length must match")
        
        purchase_order = self.db.query(PurchaseOrder).filter(PurchaseOrder.id == data.po_id).first()
        # if not purchase_order or purchase_order.status.lower() != "invoiced":
        if not purchase_order:
            raise ValueError("Purchase order not found!")  
          
        purchase_order.status = "received"

        currency_account = self.db.query(SupplierCurrencyAccount).filter(
            SupplierCurrencyAccount.id == data.supp_currency_account_id
        ).first()
        if not currency_account:
            raise ValueError("Invalid supplier currency account")

        raw_data = data.dict(exclude={"weights"})
        raw_data["supplier_id"] = currency_account.supplier_id
        raw_data["received_at"] = datetime.utcnow()

        summary = self.db.query(RawMaterialsSummary).filter_by(
            supp_id=raw_data["supplier_id"],
            category=raw_data["category"],
            degree=raw_data["degree"],
            roll_width=raw_data["roll_width"],
            gsm=raw_data["gsm"]
        ).first()

        total_weight = sum(data.weights) if data.weights else raw_data.get("weight", 0)

        if summary:
            summary.quantity += raw_data["quantity"]
            summary.weight = (summary.weight or 0) + (total_weight or 0)
            self.db.commit()
            summary_id = summary.id
        else:
            summary = RawMaterialsSummary(
                supp_id=raw_data["supplier_id"],
                category=raw_data["category"],
                degree=raw_data["degree"],
                roll_width=raw_data["roll_width"],
                gsm=raw_data["gsm"],
                paper_type=raw_data["paper_type"],
                quantity=raw_data["quantity"],
                weight=total_weight
            )
            self.db.add(summary)
            self.db.commit()
            self.db.refresh(summary)
            summary_id = summary.id

        raw = RawMaterial(**raw_data, summary_id=summary_id)
        self.db.add(raw)
        self.db.commit()
        self.db.refresh(raw)

        date_str = raw.received_at.strftime("%Y%m%d")
        paper_type_abbr = "".join(word[0] for word in raw.paper_type.split()).upper()
        raw.serial_number = f"{CATEGORY_MAP[raw.category]}-{paper_type_abbr}-{date_str}-{raw.id}".upper()
        self.db.commit()
        self.db.refresh(raw)

        paper_rolls = []
        for idx in range(data.quantity):
            weight = data.weights[idx] if data.weights else None
            roll_serial = f"{raw.serial_number}-R{idx+1}"
            roll = PaperRoll(
                raw_id=raw.id,
                roll_id=idx + 1,
                paper_type=raw.paper_type,
                gsm=raw.gsm,
                roll_width=raw.roll_width,
                job_order_id=raw.job_order_id,
                serial_number=roll_serial,
                status="available",
                degree=raw.degree,
                category=raw.category,
                summary_id=summary_id,
                weight=weight,
                po_id = raw.po_id
            )
            self.db.add(roll)
            paper_rolls.append(roll)

        self.db.commit()
        return raw


    def get_raw_materials(self) -> List[RawMaterialOut]:
        raws = self.repo.get_all()

        return [
            RawMaterialOut.model_validate(
                {
                    **raw.__dict__,
                    "supplier": SupplierOut.model_validate(raw.supplier) if raw.supplier else None,
                    "paper_rolls": [
                        PaperRollOut.model_validate(
                            {
                                **roll.__dict__,
                                "supplier": SupplierOut.model_validate(roll.purchase_order.supplier)
                                if roll.purchase_order and roll.purchase_order.supplier
                                else None,
                            }
                        )
                        for roll in raw.paper_rolls
                    ],
                }
            )
            for raw in raws
        ]


    def get_by_id(self, id: int):
        return self.repo.get_by_id(id)

    def get_by_supplier(self, supplier_name: str):
        return self.repo.get_by_supplier(supplier_name)

    def get_unpriced(self):
        return self.repo.get_unpriced()

    def update_raw_material(self, id: int, data: RawMaterialCreate):
        raw = self.repo.get_by_id(id)
        if not raw:
            return None
        for key, value in data.dict().items():
            setattr(raw, key, value)
        return self.repo.update(raw)
    
    def deduct_weight(self, raw_id: int, weight_to_deduct: float):
        raw = self.repo.get_by_id(raw_id)
        if not raw:
            raise ValueError(f"Raw material with ID {raw_id} not found")

        if raw.weight is None:
            raw.weight = 0
        raw.weight = max(raw.weight - weight_to_deduct, 0)

        summary = self.db.query(RawMaterialsSummary).filter(RawMaterialsSummary.id == raw.summary_id).first()
        if summary:
            if summary.weight is None:
                summary.weight = 0
            summary.weight = max(summary.weight - weight_to_deduct, 0)
        else:
            raise HTTPException(status_code=404, detail=f"Summary not found for raw material {raw_id}")

        self.db.commit()
        self.db.refresh(raw)
        self.db.refresh(summary)

        return {
            "message": "Weight deducted successfully",
            "raw_id": raw.id,
            "new_raw_weight": raw.weight,
            "summary_id": summary.id,
            "new_summary_weight": summary.weight
        }

    def delete_raw_material(self, id: int):
        raw = self.repo.get_by_id(id)
        if raw:
            self.repo.delete(raw)
            return True
        return False
