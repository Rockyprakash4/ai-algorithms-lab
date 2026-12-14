# Student Pass Prediction using Probability

print("===================================")
print("      STUDENT PASS PREDICTION")
print("===================================")

attendance = int(input("Enter Attendance (%): "))
internal = int(input("Enter Internal Mark (out of 100): "))
study_hours = int(input("Enter Study Hours per Day: "))

# Calculate probability

probability = 0

# Attendance contribution
if attendance >= 75:
    probability += 30
elif attendance >= 60:
    probability += 15
    probability += 25

# Study hours contribution
if study_hours >= 4:
    probability += 30
elif study_hours >= 2:
    probability += 15

# Limit probability to 100
if probability > 100:
    probability = 100

print("\n-----------------------------")
print("Pass Probability:", probability, "%")

if probability >= 70:
    print("Prediction: PASS")

elif probability >= 40:
    print("Prediction: MAY PASS")

else:
    print("Prediction: FAIL")

print("-----------------------------")