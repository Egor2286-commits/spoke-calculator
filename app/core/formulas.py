import math


def calc_spoke_length(
    erd: float,
    flange_diameter: float,
    flange_distance: float,
    total_spokes: int,
    crosses: int
) -> float:
    """
    Расчёт длины спицы по классической формуле.

    Формула:
        L = √(R^2 + r^2 + d^2 - 2 * R * r * cos(α))

    где:
        R — радиус обода (ERD / 2)
        r — радиус фланца (flange_diameter / 2)
        d — расстояние от центра втулки до фланца
        α — угол между спицами одного фланца = 360° / (спиц / 2) * crosses

    :param erd: Effective Rim Diameter (мм)
    :param flange_diameter: Диаметр фланца втулки (мм)
    :param flange_distance: Расстояние от центра до фланца (мм)
    :param total_spokes: Общее число спиц в колесе
    :param crosses: Количество крестов (перекрёстов)
    :return: Длина спицы (мм)
    """

    # Радиусы
    R = erd / 2
    r = flange_diameter / 2

    # Проверка данных
    if total_spokes <= 0 or crosses < 0:
        raise ValueError("Некорректное количество спиц или крестов")
    if total_spokes % 2 != 0:
        raise ValueError("Количество спиц должно быть чётным")

    # Угол между спицами одного фланца (в радианах)
    alpha = math.radians(360 / (total_spokes / 2) * crosses)

    # Расчёт длины спицы
    length = math.sqrt(R**2 + r**2 + flange_distance**2 - 2 * R * r * math.cos(alpha))
    return round(length, 2)
