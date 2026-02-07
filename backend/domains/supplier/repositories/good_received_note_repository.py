from shared.base import BaseRepository
from domains.supplier.models.goods_received_note import GoodsReceivedNote
from sqlalchemy.orm import joinedload

class GoodsReceivedNoteRepository(BaseRepository[GoodsReceivedNote]):
    def __init__(self, db):
        super().__init__(GoodsReceivedNote, db)

    def get_all_with_related(self):
        query = (self.db.query(GoodsReceivedNote)
                .options(
                    joinedload(GoodsReceivedNote.purchase_order),
                    joinedload(GoodsReceivedNote.product),
                    joinedload(GoodsReceivedNote.batch)
                )
        )
        return query.all()
    
    def get_all_tapes_GRN(self):
        query = (
            self.db.query(GoodsReceivedNote)
            .join(GoodsReceivedNote.component_purchase_order) 
            .options(
                joinedload(GoodsReceivedNote.component_purchase_order),
                joinedload(GoodsReceivedNote.product),
                joinedload(GoodsReceivedNote.batch)
            )
            .filter(
                GoodsReceivedNote.component_purchase_order.has(po_type="tapes") 
            )
        )
        return query.all()

    def get_by_id_with_related(self, id: int):
        query = (self.db.query(GoodsReceivedNote)
                .options(
                    joinedload(GoodsReceivedNote.purchase_order),
                    joinedload(GoodsReceivedNote.product),
                    joinedload(GoodsReceivedNote.batch)
                )
                .filter(GoodsReceivedNote.id == id)
        )
        return query.first()
    
    def get_tapes_GRN(self, id: int):
        query = (
            self.db.query(GoodsReceivedNote)
            .join(GoodsReceivedNote.component_purchase_order) 
            .options(
                joinedload(GoodsReceivedNote.tapes)
            )
            .filter(
                GoodsReceivedNote.component_purchase_order.has(po_type="tapes"),
                GoodsReceivedNote.id == id 
            )
        )
        return query.all()