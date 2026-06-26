num1=float(input("enter first number:"))
num2=float(input("enter second number:"))
print("\n choose operation:")
print("1. Addition(+)")
print("2. Subtraction(-)")
print("3. Multiplication(*)")
print("4. Division(/)")
choice=input("enter choice(1-4):")
if choice=="1":
    print("result=",num1+num2)
elif choice=="2":
    print("result=",num1-num2)
elif choice=="3":
    print("result=",num1*num2)
elif choice=="4":
    if num2!=0:
        print("result=",num1/num2)
    else:
        print(" division by zero is not allowed")
else:
    print(" invalid input")