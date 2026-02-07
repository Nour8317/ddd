from shared.base import BaseRepository
from domains.inventory.models.tape_summary import TapeSummary

class TapeSummaryRepository(BaseRepository[TapeSummary]):
    def __init__(self, db):
        super().__init__(TapeSummary, db)

    def deduct_quantity_and_weight(self, id: int, quantity: int, weight: float) -> TapeSummary:
        tape_summary = self.db.query(TapeSummary).filter(TapeSummary.id == id).first()
        if tape_summary:
            if tape_summary.total_quantity >= quantity and tape_summary.total_gross_weight >= weight:
                tape_summary.total_quantity -= quantity
                tape_summary.total_gross_weight -= weight
                self.db.commit()
                self.db.refresh(tape_summary)
                return tape_summary
            else:
                raise Exception("Insufficient quantity or weight available")
        return None

