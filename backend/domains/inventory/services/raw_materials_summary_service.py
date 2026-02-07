from sqlalchemy.orm import Session
from typing import List, Optional
from domains.inventory.repositories.raw_materials_summary_repository import RawMaterialsSummaryRepository
from domains.inventory.schemas.raw_materials_summary import RawMaterialsSummaryResponse

class RawMaterialsSummaryService:
    def __init__(self, db: Session):
        self.repository = RawMaterialsSummaryRepository(db)
    
    def get_all(self) -> List[RawMaterialsSummaryResponse]:
        results = self.repository.get_all_with_supplier()
        return [self._to_response(summary, supplier) for summary, supplier in results]
    
    def get_by_id(self, summary_id: int) -> Optional[RawMaterialsSummaryResponse]:
        result = self.repository.get_by_id_with_supplier(summary_id)
        if result:
            summary, supplier = result
            return self._to_response(summary, supplier)
        return None
    
    def _to_response(self, summary, supplier) -> RawMaterialsSummaryResponse:
        return RawMaterialsSummaryResponse(
            id=summary.id,
            category=summary.category,
            supplier_name=supplier.supplier_name if supplier else None,  
            degree=summary.degree,
            paper_type=summary.paper_type,
            roll_width=summary.roll_width,
            gsm=summary.gsm,
            quantity=summary.quantity,
            weight=summary.weight,
            supp_id=summary.supp_id
        )
