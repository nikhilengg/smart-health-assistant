# Smart Health Assistant (Basic Prototype)

# Taking input from user
height = float(input("Enter your height in meters: "))
weight = float(input("Enter your weight in kg: "))

# Calculating BMI using formula
bmi = weight / (height ** 2)

# Display BMI
print("\nYour BMI is:", round(bmi, 2))

# Giving health suggestion based on BMI
if bmi < 18.5:
    print("You are underweight. Eat more nutritious food.")
elif bmi < 25:
    print("You are healthy. Keep maintaining your lifestyle.")
elif bmi < 30:
    print("You are overweight. Try regular exercise.")
else:
    print("You are obese. Consult a doctor and improve your diet.")