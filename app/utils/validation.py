def validate_request(erd, flange_diameter_left, flange_diameter_right, total_spokes, cross):
    if cross >= total_spokes:
        raise ValueError("Cross должен быть меньше числа спиц")
    if erd <= 0:
        raise ValueError("ERD должно быть больше нуля")
