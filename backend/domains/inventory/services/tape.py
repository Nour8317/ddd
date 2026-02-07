from typing import List
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from domains.inventory.repositories.tape_repository import TapeRepository
from domains.inventory.models.tape import Tape

class TapeService:
    def __init__(self, db: Session):
        self.repo = TapeRepository(db)
        self.db = db

    def create_tape(self, tape_data: dict):
        return self.repo.create(tape_data)

    def get_tapes_by_po_id(self, po_id: int) -> List[Tape]:
        tapes = self.repo.get_tapes_by_po_id(po_id)
        return tapes
    
    def get_all_tapes(self):
        return self.repo.get_all()
    
    def get_all_by_summary_id(self, id:int):
        tapes = self.db.query(Tape).filter(Tape.summary_id == id).all()
        return tapes

    def get_tape(self, tape_id: int) -> Tape:
        tape = self.repo.get(tape_id)
        if not tape:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Tape with id {tape_id} not found"
            )
        return tape

    def delete_tape(self, tape_id: int):
        deleted = self.repo.delete(tape_id)
        if not deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Tape with id {tape_id} not found"
            )
        return {"message": "Tape deleted successfully"}

    def deduct_tape_quantity(self, tape_id: int, quantity: int, weight:float):
        tape = self.repo.get(tape_id)
        if not tape:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Tape with id {tape_id} not found"
            )
        if tape.quantity < quantity or tape.weight < weight:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Insufficient tape quantity or weight Available Quantity: {tape.quantity}, Requested: {quantity}, Available Weight: {tape.weight}, Requested: {weight}"
            )
        tape.quantity -= quantity
        self.repo.db.commit()
        self.repo.db.refresh(tape)
        return tape
    
    def get_by_serial_number(self, serial_number: str) -> Tape:
        tape = self.repo.get_by_serial_number(serial_number)
        if not tape:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Tape with serial number {serial_number} not found"
            )
        return tape

    def update_tape(self, tape_id: int, quantity: int):
        tape = self.repo.get(tape_id)
        if not tape:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Tape with id {tape_id} not found"
            )
        tape.quantity = quantity
        self.repo.db.commit()
        self.repo.db.refresh(tape)
        return tape

    def deduct_weight_and_length(
        self,
        serial_number: str,
        deducted_weight: float,
        deducted_length: float,
        deducted_by: str
    ) -> Tape:

        return self.repo.deduct_weight_and_length(
            serial_number=serial_number,
            deducted_weight=deducted_weight,
            deducted_length=deducted_length,
            deducted_by=deducted_by
        )
