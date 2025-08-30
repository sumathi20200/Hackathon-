# Simple AI Medical Prescription Verification with dynamic input
# ⚠️ Educational use only, not medical advice

drug_rules = {
    "paracetamol": {
        "adult_max_daily": 4000,   # mg/day
        "child_max_mg_per_kg": 60, # mg/kg/day
        "note": "Common pain reliever/fever reducer"
    },
    "aspirin": {
        "min_age": 12,
        "note": "Avoid in children under 12 (Reye’s syndrome risk)"
    }
}

def verify_prescription(drug, dose_mg, frequency, patient_age, weight_kg=None):
    report = []
    drug = drug.lower()

    if drug not in drug_rules:
        return [f"No rules available for {drug.title()}"]

    rules = drug_rules[drug]

    # Age restriction check
    if "min_age" in rules and patient_age < rules["min_age"]:
        report.append(f"⚠️ {drug.title()} not recommended under age {rules['min_age']}.")

    # Paracetamol check
    if drug == "paracetamol":
        total_daily = dose_mg * frequency
        if patient_age < 12 and weight_kg:
            max_daily = rules["child_max_mg_per_kg"] * weight_kg
            if total_daily > max_daily:
                report.append(f"⚠️ Dose {total_daily} mg/day exceeds child max {max_daily} mg/day.")
        else:  # Adult
            if total_daily > rules["adult_max_daily"]:
                report.append(f"⚠️ Dose {total_daily} mg/day exceeds adult max {rules['adult_max_daily']} mg/day.")

    if not report:
        report.append("✅ Prescription looks reasonable.")

    return report


# ------------------ Dynamic Input -------------------
drug = input("Enter drug name (Paracetamol/Aspirin): ")
dose = int(input("Enter dose (mg per intake): "))
freq = int(input("Enter frequency (times per day): "))
age = int(input("Enter patient age (years): "))
weight = input("Enter patient weight (kg) (press Enter if unknown): ")

weight = int(weight) if weight.strip() != "" else None

# Verify
results = verify_prescription(drug, dose, freq, age, weight)

print("\n--- Verification Report ---")
for r in results:
    print(r)