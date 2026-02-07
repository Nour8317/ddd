from domains.inventory.repositories.tape_summary_repository import TapeSummaryRepository

class TapeSummaryService:
    def __init__(self, db):
        self.repository = TapeSummaryRepository(db)

    def get_all_summaries(self):
        return self.repository.get_all()
    
    def get_summary_by_id(self, summary_id):
        return self.repository.get(summary_id)
    
    def deduct_quantity_and_weight(self, id: int, quantity: int, weight: float):
        summary = self.repository.deduct_quantity_and_weight(id, quantity, weight)
        if not summary:
            raise Exception("Tape summary not found or insufficient quantity/weight")
        return summary