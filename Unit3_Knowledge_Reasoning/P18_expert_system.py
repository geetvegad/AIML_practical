RULES = [
    ({"no_start", "no_lights"}, "Battery is dead"),
    ({"no_start", "lights_ok"}, "Starter motor or fuel problem"),
    ({"overheating", "low_coolant"}, "Coolant leak"),
    ({"brake_noise"}, "Brake pads worn out"),
]
SYMPTOMS = sorted({s for cond, _ in RULES for s in cond})
print("Symptoms:", ", ".join(SYMPTOMS))
facts = {s.strip() for s in (input("Enter symptoms (comma separated): ") or "no_start, no_lights").split(",")}
found = [d for cond, d in RULES if cond <= facts]
print("Diagnosis:", "; ".join(found) if found else "Unknown, consult a mechanic")
