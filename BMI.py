weight = float(input("enter weight: "))
height = float(input("enter height: "))

BMI = weight/((height*0.3048)**2)
if(BMI < 18.5):
    print("underweight")
elif(18.5 <= BMI < 24.9):
    print("normal")
elif(25 <= BMI < 29.9):
    print("over weight")
elif(BMI >= 30):
    print("obesity")
else:
    print("invalid")