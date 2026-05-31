# To Cearte a Simple Calculator in Python
print("Welcome to Simple calculator")

num1=float(input("Enter the first number:"))
num2=float(input("Enter the second number:"))

print("\n select the operation you want to perform:")

print("1. Addition(+)")
print("2. subtraction(-)")
print("3. multiplication(*)")
print("4. division(/)")

choise=input("\n Enter your choise (1/2/3/4):")

if choise=='1':
    print("The addition of two numbers is:",num1+num2)

elif choise=='2':
    print("The subtraction of two numbers is:",num1-num2)

elif choise=='3':
    print("The multiplication of two numbers is:",num1*num2)

elif choise=='4':
    print("The division of two numbers is:",num1/num2)

else:
    print("Invalid input")
