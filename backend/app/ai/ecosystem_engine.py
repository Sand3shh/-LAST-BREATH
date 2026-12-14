from ..schemas import EcosystemState

def recommendations(state: EcosystemState) -> dict:
    """Transparent deterministic rules; this is not a machine-learning model."""
    actions = []
    if state.water_quality < 45:
        actions.append({"priority": "high", "action": "repair_purifier", "reason": "Water quality is limiting wildlife recovery."})
    if state.soil_health < 35:
        actions.append({"priority": "high", "action": "restore_soil", "reason": "Low soil health reduces the chance that new vegetation will establish."})
    if state.pollution > 45:
        actions.append({"priority": "medium", "action": "collect_waste", "reason": "Pollution is still high; remove river waste and scrap."})
    if state.vegetation_coverage < 25:
        actions.append({"priority": "medium", "action": "plant_native_trees", "reason": "Vegetation cover is low; plant after preparing the soil."})
    if state.biodiversity >= 45 and state.wildlife_population < 5:
        actions.append({"priority": "low", "action": "build_habitat", "reason": "Biodiversity is improving, but wildlife needs habitat."})
    if not actions:
        actions.append({"priority": "low", "action": "continue_balanced_restoration", "reason": "Current indicators support continued gradual recovery."})
    deficit = max(0, 45-state.soil_health)*.2 + max(0,45-state.water_quality)*.15 + max(0,state.pollution-30)*.12
    return {"engine": "deterministic_fallback", "is_machine_learning": False, "recommendations": actions,
            "prediction": {"horizon": "next restoration actions", "recovery_index_change_scenario": round(min(100, deficit)),
                           "note": "Scenario estimate from rules; not a measured ecological forecast."}}
