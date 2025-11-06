from fastapi import FastAPI, Request, Form, Depends
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.core.formulas import calc_spoke_length
from app.db.database import get_db, init_db
from app.db import crud
from app.models.requests import SpokeCalcRequest
import logging

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Spoke Calculator Web", version="1.0.0")

# Подключение статики и шаблонов
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")


@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    """Главная страница"""
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/result", response_class=HTMLResponse)
def calculate_result(
        request: Request,
        erd: float = Form(...),
        flange_diameter_left: float = Form(...),
        flange_diameter_right: float = Form(...),
        flange_distance_left: float = Form(...),
        flange_distance_right: float = Form(...),
        total_spokes: int = Form(...),
        cross: int = Form(...),
        db: Session = Depends(get_db)
):
    """Обработка формы расчёта длины спиц"""
    try:
        if cross >= total_spokes:
            return templates.TemplateResponse("error.html", {
                "request": request,
                "error": f"Cross ({cross}) должен быть меньше числа спиц ({total_spokes})"
            })

        if total_spokes % 2 != 0:
            return templates.TemplateResponse("error.html", {
                "request": request,
                "error": f"Количество спиц должно быть чётным (получено: {total_spokes})"
            })

        # Расчёт длин спиц
        left_length = calc_spoke_length(
            erd, flange_diameter_left, flange_distance_left, total_spokes, cross
        )
        right_length = calc_spoke_length(
            erd, flange_diameter_right, flange_distance_right, total_spokes, cross
        )

        holes = []
        for i in range(total_spokes):
            side = "left" if i % 2 == 0 else "right"
            length = left_length if side == "left" else right_length
            holes.append({
                "hole": i + 1,
                "side": side,
                "length": round(length, 2)
            })

        result_data = {
            "spoke_lengths": holes,
            "erd": erd,
            "total_spokes": total_spokes,
            "cross": cross,
            "left_length": round(left_length, 2),
            "right_length": round(right_length, 2)
        }

        # Сохранение в базу
        req_obj = SpokeCalcRequest(
            erd=erd,
            flange_diameter_left=flange_diameter_left,
            flange_diameter_right=flange_diameter_right,
            flange_distance_left=flange_distance_left,
            flange_distance_right=flange_distance_right,
            total_spokes=total_spokes,
            cross=cross
        )

        crud.save_calculation(db, req_obj, {
            "left": round(left_length, 2),
            "right": round(right_length, 2)
        })

        logger.info(f"Расчёт завершён: ERD={erd}, спиц={total_spokes}, cross={cross}")

        return templates.TemplateResponse("result.html", {
            "request": request,
            "result": result_data
        })

    except ValueError as e:
        logger.error(f"Ошибка ввода: {e}")
        return templates.TemplateResponse("error.html", {
            "request": request,
            "error": f"Ошибка ввода данных: {e}"
        })
    except Exception as e:
        logger.error(f"Неожиданная ошибка: {e}")
        return templates.TemplateResponse("error.html", {
            "request": request,
            "error": f"Произошла ошибка при расчёте: {e}"
        })


@app.get("/history", response_class=HTMLResponse)
def show_history(request: Request, db: Session = Depends(get_db)):
    """Страница истории расчетов"""
    try:
        rows = crud.get_history(db, limit=100)
        return templates.TemplateResponse("history.html", {
            "request": request,
            "rows": rows
        })
    except Exception as e:
        logger.error(f"Ошибка при загрузке истории: {e}")
        return templates.TemplateResponse("error.html", {
            "request": request,
            "error": f"Ошибка при загрузке истории: {e}"
        })


@app.get("/health")
def health_check():
    """Проверка состояния API"""
    return {"status": "ok", "message": "Spoke Calculator работает"}


@app.get("/api/calculations")
def get_calculations_api(db: Session = Depends(get_db), limit: int = 10):
    """API для истории"""
    calculations = crud.get_history(db, limit=limit)
    return {
        "calculations": [
            {
                "id": calc.id,
                "erd": calc.erd,
                "flange_diameter_left": calc.flange_diameter_left,
                "flange_diameter_right": calc.flange_diameter_right,
                "flange_distance_left": calc.flange_distance_left,
                "flange_distance_right": calc.flange_distance_right,
                "total_spokes": calc.total_spokes,
                "cross": calc.cross,
                "spoke_length_left": calc.spoke_length_left,
                "spoke_length_right": calc.spoke_length_right,
                "created_at": calc.created_at.isoformat()
            }
            for calc in calculations
        ],
        "total_count": len(calculations)
    }


@app.delete("/api/calculations/{calculation_id}")
def delete_calculation_api(calculation_id: int, db: Session = Depends(get_db)):
    """API для удаления расчёта"""
    success = crud.delete_calculation(db, calculation_id)
    if success:
        return {"message": f"Расчёт {calculation_id} удалён"}
    else:
        return {"error": f"Расчёт {calculation_id} не найден"}, 404


@app.on_event("startup")
def on_startup():
    """Инициализация при запуске"""
    try:
        init_db()
        logger.info("База данных инициализирована")
    except Exception as e:
        logger.error(f"Ошибка инициализации БД: {e}")
        raise


@app.on_event("shutdown")
def on_shutdown():
    """При завершении работы"""
    logger.info("Приложение завершает работу")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
