print("===== MEDICAL EXPERT SYSTEM =====")

print("Answer the following questions with yes or no.")

fever = input("Do you have fever? ").lower()
cough = input("Do you have cough? ").lower()
headache = input("Do you have headache? ").lower()
sore_throat = input("Do you have sore throat? ").lower()

if fever == "yes" and cough == "yes":
    print("\nPossible condition: Flu")

elif fever == "yes" and headache == "yes":
    print("\nPossible condition: Viral Fever")

elif cough == "yes" and sore_throat == "yes":
    print("\nPossible condition: Throat Infection")

elif headache == "yes":
    print("\nPossible condition: Headache")

else:
    print("\nNo matching condition found.")

print("\nPlease consult a qualified doctor for medical advice.")