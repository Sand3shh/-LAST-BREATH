from typing import Any

def recommend(state: dict[str, Any]) -> dict[str, Any]:
    """Deterministic fallback shared by the local service when no model is present."""
    soil = float(state.get("soil_health", 0)); water = float(state.get("water_quality", 0))
    pollution = float(state.get("pollution", 100)); bio = float(state.get("biodiversity", 0))
    vegetation = float(state.get("vegetation_coverage", 0)); wildlife = int(state.get("wildlife_population", 0))
    actions = []
    for condition, rec in [
        (water < 45, ("repair_purifier", "high", "Water quality is limiting wildlife recovery.")),
        (soil < 35, ("restore_soil", "high", "Low soil health reduces successful vegetation growth.")),
        (pollution > 45, ("collect_waste", "medium", "Pollution remains high; remove river waste.")),
        (vegetation < 25, ("plant_native_trees", "medium", "Vegetation cover is low; plant after preparing soil.")),
        (bio >= 45 and wildlife < 5, ("build_habitat", "low", "Biodiversity is improving, but wildlife needs habitat.")),
    ]:
        if condition: actions.append({"action": rec[0], "priority": rec[1], "reason": rec[2]})
    if not actions: actions.append({"action": "continue_balanced_restoration", "priority": "low", "reason": "Indicators support gradual recovery."})
    delta = min(100, round(max(0,45-soil)*.2 + max(0,45-water)*.15 + max(0,pollution-30)*.12))
    return {"recommendations": actions, "prediction": {"horizon": "next restoration actions", "recovery_index_change_scenario": delta, "note": "Rule based scenario estimate; not a measured forecast."}}
