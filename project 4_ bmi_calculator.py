# BMI Calculator

weight=float(input("enter your weight in kg  :"))
height=float(input("enter your height in meters : "))

if weight <=0 or height<=0:
    print("invalid input! weight and height must be greater than zero .")

else:
    bmi= weight/ (height **2)
    print("your BMI is:", round(bmi,1))

    if bmi < 18.5:
        print("category: underweight")

    elif bmi < 25:
        print("category: normal weight")

    elif bmi < 30:
        print("Category: Overweight")

    else:
        print("category : obese")

