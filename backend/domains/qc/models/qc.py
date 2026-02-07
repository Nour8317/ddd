from sqlalchemy import Column, Integer, String, Float, Text, ForeignKey, CheckConstraint, TIMESTAMP
from sqlalchemy.orm import relationship
from core.database import Base
from datetime import datetime


class QC(Base):
    __tablename__ = "qc"

    id = Column(Integer, primary_key=True, index=True)
    bct = Column(Text)
    weight = Column(Float)
    status = Column(String(100))
    created_at = Column(TIMESTAMP, default=datetime.utcnow)

    american_box_job_order_id = Column(Integer, ForeignKey("job_order_american_box.id"))
    sheet_carton_job_order_id = Column(Integer, ForeignKey("job_order_sheet_carton.id"))
    rolls_job_order_id = Column(Integer, ForeignKey("job_order_rolls.id"))
    item_id = Column(Integer,nullable=True)
    job_order_id = Column(Integer, ForeignKey("job_orders.id"))


    job_order_american_box = relationship("JobOrderAmericanBox", lazy="joined")
    job_order_sheet_carton = relationship("JobOrderSheetCarton", lazy="joined")
    job_order_rolls = relationship("JobOrderRolls", lazy="joined")
    job_order = relationship("JobOrder", lazy="joined")
    # storage = relationship("Storage", uselist=False, back_populates="qc")
    __table_args__ = (
        CheckConstraint(
            "(american_box_job_order_id IS NOT NULL)::int + "
            "(sheet_carton_job_order_id IS NOT NULL)::int + "
            "(rolls_job_order_id IS NOT NULL)::int = 1",
            name="only_one_item_type",
        ),
    )

    @property   
    def item(self):
        if self.job_order_american_box:
            return self.job_order_american_box.american_box
        elif self.job_order_sheet_carton:
            return self.job_order_sheet_carton.sheet_carton
        elif self.job_order_rolls:
            return self.job_order_rolls.rolls
        return None


    @property
    def item(self):
        if self.job_order_american_box:
            return self.job_order_american_box.american_box
        elif self.job_order_sheet_carton:
            return self.job_order_sheet_carton.sheet_carton
        elif self.job_order_rolls:
            return self.job_order_rolls.rolls
        return None

    @item.setter
    def item(self, value):
        if self.job_order_american_box:
            self.job_order_american_box.american_box = value
        elif self.job_order_sheet_carton:
            self.job_order_sheet_carton.sheet_carton = value
        elif self.job_order_rolls:
            self.job_order_rolls.rolls = value