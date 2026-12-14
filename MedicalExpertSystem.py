# Simple Medical Expert System

print("===================================")
print("     MEDICAL EXPERT SYSTEM")
print("===================================")

print("\nEnter your symptoms:")
print("1. Fever")
print("2. Cough")
print("3. Cold")
print("4. Headache")
print("5. Body Pain")
print("6. Stomach Pain")

fever = input("\nDo you have Fever? (yes/no): ").lower()
cough = input("Do you have Cough? (yes/no): ").lower()
cold = input("Do you have Cold? (yes/no): ").lower()
headache = input("Do you have Headache? (yes/no): ").lower()
body_pain = input("Do you have Body Pain? (yes/no): ").lower()
stomach_pain = input("Do you have Stomach Pain? (yes/no): ").lower()

print("\n----------- RESULT -----------")

# Knowledge Base / Inference Rules

if fever == "yes" and cough == "yes" and body_pain == "yes":
    print("Possible Condition: Flu")

elif fever == "yes" and cold == "yes" and headache == "yes":
    print("Possible Condition: Common Cold")

elif stomach_pain == "yes" and fever == "yes":
    print("Possible Condition: Stomach Infection")

elif headache == "yes" and body_pain == "yes":
    print("Possible Condition: General Viral Infection")

elif cold == "yes" and cough == "yes":
    print("Possible Condition: Common Cold")

else:
    print("Condition could not be identified.")

print("\nNote: This is an educational expert-system demonstration.")
print("Please consult a qualified medical professional for diagnosis.")