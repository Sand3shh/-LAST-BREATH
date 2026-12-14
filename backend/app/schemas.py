from pydantic import BaseModel, ConfigDict, Field

class PlayerIn(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    player_id: str = Field(min_length=3, max_length=80, pattern=r"^[A-Za-z0-9_-]+$")

class SaveIn(BaseModel):
    state: dict = Field(max_length=10000)

class EcosystemState(BaseModel):
    biodiversity: float = Field(ge=0, le=100)
    soil_health: float = Field(ge=0, le=100)
    water_quality: float = Field(ge=0, le=100)
    pollution: float = Field(ge=0, le=100)
    vegetation_coverage: float = Field(ge=0, le=100)
    wildlife_population: int = Field(ge=0, le=10000)
    available_resources: dict[str, int] = Field(default_factory=dict)
    progress: dict = Field(default_factory=dict)

class MissionIn(BaseModel):
    progress: dict = Field(max_length=500)
