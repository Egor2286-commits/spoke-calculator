from pydantic import BaseModel, Field, conint, confloat

class SpokeCalcRequest(BaseModel):
    erd: confloat(gt=0) = Field(..., description="Effective Rim Diameter (мм)")
    flange_diameter_left: confloat(gt=0)
    flange_diameter_right: confloat(gt=0)
    flange_distance_left: confloat(ge=0)
    flange_distance_right: confloat(ge=0)
    total_spokes: conint(gt=0)
    cross: conint(ge=0)