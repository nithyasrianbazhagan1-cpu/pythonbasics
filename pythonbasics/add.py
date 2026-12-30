num1=int(input("Enter the first number:"))
num2=int(input("Enter the second number:"))
num3=num1+num2
if num3%2!=0:
    print(f"The sum of {num1} and {num2} is {num3} and it is odd")
else:
    print(f"The sum of {num1} and {num2} is {num3} and it is even")