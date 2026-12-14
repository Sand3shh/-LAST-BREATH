"""Optional local OpenVINO adapter. Expected ONNX input: float32 [1,8].
Features: biodiversity, soil, water, pollution, vegetation, wildlife, wood, seeds.
Expected output: float32 [1,6]: five action scores in that order and one recovery score.
Without a configured compatible model, the transparent rules service is used.
"""
import os, time
from pathlib import Path
from typing import Any
import numpy as np
from fastapi import FastAPI
from pydantic import BaseModel, Field
from ecosystem_engine import recommend

MODEL_PATH = Path(os.getenv("OPENVINO_MODEL", "models/ecosystem_advisor.onnx"))
app = FastAPI(title="Last Breath Local Ecosystem AI")
core = compiled = None
load_error = None
try:
    from openvino import Core
    if MODEL_PATH.is_file():
        core = Core(); compiled = core.compile_model(str(MODEL_PATH), "CPU")
except Exception as exc:
    load_error = str(exc)

class State(BaseModel):
    biodiversity: float = Field(ge=0, le=100)
    soil_health: float = Field(ge=0, le=100)
    water_quality: float = Field(ge=0, le=100)
    pollution: float = Field(ge=0, le=100)
    vegetation_coverage: float = Field(ge=0, le=100)
    wildlife_population: int = Field(ge=0)
    available_resources: dict[str, int] = Field(default_factory=dict)
    progress: dict[str, Any] = Field(default_factory=dict)

@app.get("/api/health")
def health():
    return {"status": "ok", "engine": "openvino_cpu" if compiled else "deterministic_fallback", "model_available": bool(compiled), "load_error": load_error}

@app.post("/api/ai/recommendations")
def infer(state: State):
    start = time.perf_counter(); data = state.model_dump()
    if compiled is None:
        return {**recommend(data), "engine": "deterministic_fallback", "is_machine_learning": False, "inference_ms": round((time.perf_counter()-start)*1000, 3), "model_status": load_error or "No compatible ONNX model configured."}
    inv = data["available_resources"]
    vector = np.array([[data["biodiversity"], data["soil_health"], data["water_quality"], data["pollution"], data["vegetation_coverage"], data["wildlife_population"], inv.get("wood",0), inv.get("seeds",0)]], dtype=np.float32)
    try:
        output = np.asarray(compiled([vector])[compiled.output(0)]).reshape(-1)
        if output.size != 6: raise ValueError("Expected six outputs: five action scores and a recovery score")
        names = ["repair_purifier", "restore_soil", "collect_waste", "plant_native_trees", "build_habitat"]
        scores = output[:5].astype(float)
        order = np.argsort(scores)[::-1][:3]
        return {"engine":"openvino_cpu", "is_machine_learning":True,
                "recommendations":[{"action":names[int(i)], "score":round(float(scores[i]),5)} for i in order],
                "prediction":{"horizon":"model output", "recovery_index_change_scenario":round(float(output[5]),3)},
                "inference_ms":round((time.perf_counter()-start)*1000,3)}
    except Exception as exc:
        return {**recommend(data), "engine":"deterministic_fallback", "is_machine_learning":False,
                "inference_ms":round((time.perf_counter()-start)*1000,3), "model_status":str(exc)}
