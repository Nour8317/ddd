from sqlalchemy import Column, Float, ForeignKey, Integer, String, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from core.database import Base


class TapeTypes(Base):
    __tablename__ = "tape_types"
    id = Column(Integer, primary_key=True, index=True)
    type_name = Column(String, nullable= True)
    code = Column(String, nullable= True)