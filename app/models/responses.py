from pydantic import BaseModel
from typing import Optional

class SpokeCalcResult(BaseModel):
    """Результат расчета длины спиц"""
    spoke_length_left: float
    spoke_length_right: float
    note: Optional[str] = "Длины округлены до 0.01 мм."

class ErrorResponse(BaseModel):
    """Модель для ответов с ошибками"""
    detail: str
    error_code: Optional[str] = None

class CalculationResponse(BaseModel):
    """Ответ для веб-интерфейса с результатами расчета"""
    erd: float
    total_spokes: int
    cross: int
    left_length: float
    right_length: float
    flange_diameter_left: float
    flange_diameter_right: float
    flange_distance_left: float
    flange_distance_right: float