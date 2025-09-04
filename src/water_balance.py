# Pseudocode — keep simple for MVP
Kc = {
  ("wheat","seedling"): 0.4, ("wheat","vegetative"): 0.9,
  ("wheat","flowering"): 1.1, ("wheat","maturity"): 0.7,
  # add rice/maize...
}

FIELD_CAPACITY = 45.0   # % soil moisture (example)
REPLENISH_TO = 35.0     # target after irrigation (avoid overwatering)

def etc_mm(tmean_c, kc, eto_mm=None):
    # If eto_mm not supplied, approximate from temperature only (MVP)
    if eto_mm is None:
        eto_mm = max(0.0, 0.15 * (tmean_c - 5))  # simple temp-based approx
    return eto_mm * kc

def suggest_irrigation_mm(soil_moisture_pct, etc_mm_value):
    # Simple linear rule to bring moisture towards REPLENISH_TO
    if soil_moisture_pct >= REPLENISH_TO:
        return 0.0
    deficit = REPLENISH_TO - soil_moisture_pct
    return max(0.0, round(deficit + etc_mm_value, 1))
