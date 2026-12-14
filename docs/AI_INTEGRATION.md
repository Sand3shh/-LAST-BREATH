# AI integration

## Ecosystem Advisor

Inputs are biodiversity, soil health, water quality, pollution, vegetation coverage, wildlife count, available resource counts and progress. Values are validated to a 0–100 range where appropriate. The deterministic fallback prioritizes:

1. Purifier repair when water quality is below 45.
2. Soil restoration below 35.
3. Waste cleanup when pollution exceeds 45.
4. Planting when vegetation coverage is below 25.
5. Habitat when biodiversity is at least 45 but wildlife remains sparse.

When no threshold applies, it recommends balanced restoration. The recovery value is an illustrative rule-based scenario estimate. It is not a forecast of real ecosystems and is not model output.

## OpenVINO CPU adapter

Run from the repository root after installing `ai-service/requirements.txt`:

```powershell
py -m venv .venv-ai
.\.venv-ai\Scripts\Activate.ps1
pip install -r ai-service/requirements.txt
$env:OPENVINO_MODEL='ai-service/models/ecosystem_advisor.onnx'
uvicorn openvino_service:app --app-dir ai-service --host 127.0.0.1 --port 8010
```

`GET /api/health` reports whether OpenVINO loaded a model. `POST /api/ai/recommendations` accepts the same JSON state as the backend endpoint. The fallback works when OpenVINO or the model is absent; model load/inference errors are returned as status metadata and fall back to rules.

### ONNX contract expected by the adapter

- Input: one `float32` tensor shaped `[1,8]`: biodiversity, soil health, water quality, pollution, vegetation coverage, wildlife population, wood count, seed count.
- Output: one `float32` tensor shaped `[1,6]`: scores for repair purifier, restore soil, collect waste, plant trees, build habitat, then a recovery scenario score.
- The adapter chooses up to three actions with highest scores and reports inference time. It does not bundle or train a model. Scores should only be interpreted if a supplied model was trained and validated for this exact contract.

Hosted deployment uses the FastAPI deterministic fallback; it never depends on OpenVINO being installed on a player's computer.
