from fastapi import HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
from domains.supplier.repositories.good_received_note_repository import GoodsReceivedNoteRepository
from domains.supplier.schemas.goods_received_note import GoodsReceivedNoteCreate, GoodsReceivedNoteUpdate
from domains.supplier.models.goods_received_note import GoodsReceivedNote
from domains.inventory.services.tape import TapeService


class GoodsReceivedNoteService:
    def __init__(self, db: Session):
        self.repo = GoodsReceivedNoteRepository(db)
        self.tape_service = TapeService(db)

    def get(self, id: int):
        grn = self.repo.get_by_id_with_related(id)
        if not grn:
            raise HTTPException(status_code=404, detail=f"Goods Received Note {id} not found")
        return grn

    def get_tapes_GRN_by_id(self, id: int):
        grn = self.repo.get_tapes_GRN(id)
        if not grn:
            raise HTTPException(status_code=404, detail=f"Goods Received Note {id} not found")
        return grn

    def get_all(self):
        grn = self.repo.get_all_with_related()
        if not grn:
            raise HTTPException(status_code=404, detail="No Goods Received Notes found")
        return grn
    
    def get_tapes_GRN(self):
        grn = self.repo.get_all_tapes_GRN()
        if not grn:
            raise HTTPException(status_code=404, detail="No Goods Received Notes found")
        return grn
    
    
    def create(self, obj_in: GoodsReceivedNoteCreate, current_user_id: int) -> GoodsReceivedNote:
        if obj_in.component_purchase_order_id:
            tapes = self.tape_service.get_tapes_by_po_id(obj_in.component_purchase_order_id)
            if not tapes:
                raise HTTPException(
                    status_code=404,
                    detail=f"No tapes found for Component Purchase Order ID {obj_in.component_purchase_order_id}"
                )
        
        data = obj_in.dict()
        data['received_by'] = current_user_id
        grn = self.repo.create(data)

        today = datetime.now().strftime("%Y%m%d")
        if not grn.batch_no:
            grn_number = f"GRN-{today}-{grn.id}"
        else:
            grn_number = f"GRN-{today}-{grn.id}-{grn.batch_no}"

        if obj_in.component_purchase_order_id:
            for tape in tapes:
                tape.grn_id = grn.id
                self.repo.db.commit()
                self.repo.db.refresh(tape)
                
        return self.repo.update(grn.id, {"grn_number": grn_number})

    def update(self, id: int, obj_in: GoodsReceivedNoteUpdate):
        return self.repo.update(id, obj_in.dict(exclude_unset=True))

    def delete(self, id: int):
        return self.repo.delete(id)
