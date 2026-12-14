# Gameplay demonstration checklist

1. Start a new game and show that the explorer remains stationary before input.
2. Walk with WASD, release keys to stop, test diagonal movement, sprint and a single jump.
3. Open a panel while moving, switch browser tabs, return and confirm the game remains paused.
4. Access the research terminal and read the first objective.
5. Collect wood, use the workbench and craft the restoration shovel.
6. Find a seed pod, equip the shovel and plant on clear ground; show the local environment response.
7. Open the Advisor and explain that recommendations are currently deterministic, with no bundled ML model.
8. Optional: run the FastAPI service and demonstrate `/docs`, guest save, and `/api/ai/recommendations`.
9. Optional Intel demonstration: run the local service and show fallback health when no compatible ONNX model is configured. Do not present fallback output as OpenVINO inference.
