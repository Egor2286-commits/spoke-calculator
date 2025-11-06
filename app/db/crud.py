from sqlalchemy.orm import Session
from app.db import models
from app.models.requests import SpokeCalcRequest
from app.models.responses import CalculationResponse


def save_calculation(db: Session, req: SpokeCalcRequest, result: dict):
    """Сохранение нового расчёта"""
    db_calc = models.Calculation(
        erd=req.erd,
        flange_diameter_left=req.flange_diameter_left,
        flange_diameter_right=req.flange_diameter_right,
        flange_distance_left=req.flange_distance_left,
        flange_distance_right=req.flange_distance_right,
        total_spokes=req.total_spokes,
        cross=req.cross,
        spoke_length_left=result["left"],
        spoke_length_right=result["right"],
    )
    db.add(db_calc)
    db.commit()
    db.refresh(db_calc)
    return db_calc


def get_history(db: Session, limit: int = 50):
    """Получение последних расчётов"""
    return (
        db.query(models.Calculation)
        .order_by(models.Calculation.created_at.desc())
        .limit(limit)
        .all()
    )


def delete_calculation(db: Session, calculation_id: int) -> bool:
    """Удаление расчёта по ID"""
    calc = db.query(models.Calculation).filter(models.Calculation.id == calculation_id).first()
    if calc:
        db.delete(calc)
        db.commit()
        return True
    return False
