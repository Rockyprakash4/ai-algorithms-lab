
# Inference Rules – Rule-Based Medical Expert System
def expert_system():
    print("--- Medical Diagnosis Expert System ---")
    print("Please answer with 'yes' or 'no'\n")

    fever = input("Do you have fever? ").strip().lower() == 'yes'
    cough = input("Do you have cough? ").strip().lower() == 'yes'
    headache = input("Do you have headache? ").strip().lower() == 'yes'
    runny_nose = input("Do you have a runny nose? ").strip().lower() == 'yes'

    # Inference Engine (IF-THEN Rules)
    if fever and cough and headache:
        result = "Probable Flu (Influenza)"
    elif fever and runny_nose:
        result = "Probable Common Cold"
    elif cough and not fever:
        result = "Allergy or Mild Throat Infection"
    elif headache and not fever:
        result = "Tension Headache or Migraine"
    else:
        result = "Symptoms inconclusive. Please consult a doctor."

    print("\nDiagnosis Result:", result)

expert_system()