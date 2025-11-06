from datetime import datetime
from sqlalchemy import Column, Integer, Float, DateTime
from app.db.database import Base


class Calculation(Base):
    """
    Модель расчёта длины спиц.
    Сохраняет параметры колеса и результат для истории.
    """
    __tablename__ = "calculations"

    id = Column(Integer, primary_key=True, index=True)
    erd = Column(Float, nullable=False)
    flange_diameter_left = Column(Float, nullable=False)
    flange_diameter_right = Column(Float, nullable=False)
    flange_distance_left = Column(Float, nullable=False)
    flange_distance_right = Column(Float, nullable=False)
    total_spokes = Column(Integer, nullable=False)
    cross = Column(Integer, nullable=False)

    spoke_length_left = Column(Float, nullable=False)
    spoke_length_right = Column(Float, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)
