
# Trotro Fare Estimator (GH₵)

# INPUT
distance = float(input("Enter the distance in km: "))
peak_time = input("Is it peak time? (Yes/No): ")
student = input("Are you a student? (Yes/No): ")

# PROCESS

# Determine base fare according to distance
if distance <= 5:
    fare = 2.00
elif distance <= 15:
    fare = 4.00
else:
    fare = 7.00

# Add peak time charge
if peak_time == "Yes":
    fare = fare + (fare * 0.20)
else:
    fare = fare

# Apply student discount
if student == "Yes":
    fare = fare - (fare * 0.25)
else:
    fare = fare

# OUTPUT
print("Distance:", distance, "km")

if peak_time == "Yes":
    print("Peak time: Yes")
else:
    print("Peak time: No")

if student == "Yes":
    print("Student discount: Applied")
else:
    print("Student discount: Not applied")

print("Estimated fare: GH₵", fare)
