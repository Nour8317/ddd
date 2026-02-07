from domains.supplier.models.component_purchase_order import ComponentPurchaseOrder
from domains.inventory.models.deduction_history import DeductionHistory
from shared.base import BaseRepository
from domains.inventory.models.tape import Tape
from domains.inventory.models.tape_summary import TapeSummary
from domains.supplier.models.supplier_currency_account import SupplierCurrencyAccount
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from datetime import date

class TapeRepository(BaseRepository[Tape]):
    def __init__(self, db: Session):
        super().__init__(Tape, db)


    def create(self, obj: dict) -> list[Tape]:
        currency_account_id = obj.get("supplier_currency_account_id")

        if currency_account_id:
            supplier_account = (
                self.db.query(SupplierCurrencyAccount)
                .filter(SupplierCurrencyAccount.id == currency_account_id)
                .first()
            )

            if not supplier_account:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"Supplier currency account with id {currency_account_id} not found"
                )

            obj["supplier_id"] = supplier_account.supplier_id

        gross_weights = obj.pop("gross_weights")  

        created_tapes: list[Tape] = []
        today = date.today().strftime("%Y%m%d")

        for weight in gross_weights:
            tape_data = obj.copy()
            tape_data["gross_weight"] = weight

            net_weight = weight - 3  
            thickness = tape_data.get("thickness", 0.0) 
            if not isinstance(thickness, float) or thickness <= 0:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Invalid thickness value for tape"
                )
            length = net_weight / (1.28 * 0.001 * thickness)  
            tape_data["length"] = length

            tape: Tape = super().create(tape_data)

            if tape.po_id:
                purchase_order = (
                    self.db.query(ComponentPurchaseOrder)
                    .filter(ComponentPurchaseOrder.id == tape.po_id)
                    .first()
                )
                if purchase_order:
                    purchase_order.status = "received"

            tape.serial_number = f"{tape.code}-{tape.width}-{today}-{tape.id}"

            created_tapes.append(tape)

        self.db.commit()

        for tape in created_tapes:
            self.db.refresh(tape)

        return created_tapes

    
    def deduct_quantity(self, id: int, quantity: int, weight:float) -> Tape:
        tape = self.db.query(Tape).filter(Tape.id == id).first()
        if tape:
            if tape.quantity >= quantity and tape.weight >= weight:
                tape.quantity -= quantity
                tape.weight -= weight
                self.db.commit()
                self.db.refresh(tape)
                return tape
            else:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Insufficient quantity or weight available"
                )
        return None
    
    def get_tapes_by_po_id(self, po_id: int) -> list[Tape]:
        tapes = self.db.query(Tape).filter(Tape.po_id == po_id).all()
        return tapes

    def deduct_weight_and_length(
        self,
        serial_number: str,
        deducted_weight: float,
        deducted_length: float,
        deducted_by: str
    ) -> Tape:

        tape = self.db.query(Tape).filter(Tape.serial_number == serial_number, Tape.status == "available").first()
        
        if not tape:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Tape with serial number {serial_number} not found or not available"
            )

        if deducted_weight < 0 or deducted_length < 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Deduction amounts cannot be negative"
            )
        
        if tape.gross_weight is not None and tape.gross_weight < deducted_weight:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Insufficient weight. Available: {tape.gross_weight}, Requested: {deducted_weight}"
            )
        
        if tape.length is not None and tape.length < deducted_length:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Insufficient length. Available: {tape.length}, Requested: {deducted_length}"
            )

        tape.gross_weight = (tape.gross_weight or 0) - deducted_weight
        tape.length = (tape.length or 0) - deducted_length
        
        if (tape.gross_weight is not None and tape.gross_weight <= 0) or \
        (tape.length is not None and tape.length <= 0):
            tape.status = "used"
        
        deduction_record = DeductionHistory(
            tape_id=tape.id,
            deducted_weight=deducted_weight,
            deducted_length=deducted_length,
            deducted_by=deducted_by
        )
        
        self.db.add(deduction_record)
        
        self.db.commit()
        self.db.refresh(tape)
        
        if tape.summary_id:
            self._update_tape_summary(tape.summary_id)
        
        return tape

    def _update_tape_summary(self, summary_id: int) -> None:
        tape_summary = self.db.query(TapeSummary).filter(
            TapeSummary.id == summary_id
        ).first()
        
        if not tape_summary:
            return

        tapes = self.db.query(Tape).filter(
            Tape.summary_id == summary_id, 
            Tape.status == "available"
        ).all()

        total_weight = sum(tape.gross_weight or 0 for tape in tapes)
        total_quantity = len(tapes)
        
        tape_summary.total_gross_weight = total_weight
        tape_summary.total_quantity = total_quantity
        
        self.db.commit()

    def get_by_serial_number(self, serial_number: str) -> Tape:
        tape = self.db.query(Tape).filter(Tape.serial_number == serial_number).first()
        return tape