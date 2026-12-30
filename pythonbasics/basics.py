
# 1. Variables and Data Types

name = "Nithyasri"
age = 20
cgpa = 8.88
is_student = True

print("Name:", name)
print("Age:", age)
print("CGPA:", cgpa)
print("Student:", is_student)

# Checking data types
print(type(name))
print(type(age))
print(type(cgpa))
print(type(is_student))


# 2. Input and Output

user_name = input("Enter your name: ")
print(f"Welcome, {user_name}!")


# 3. Type Conversion

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("Addition:", num1 + num2)


# 4. Operators

a = 10
b = 3

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Modulus:", a % b)
print("Power:", a ** b)


# 5. If, Elif and Else

marks = int(input("Enter your marks: "))

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Needs improvement")


# 6. For Loop

for i in range(1, 6):
    print(i)


# 7. While Loop

count = 1

while count <= 5:
    print("Count:", count)
    count += 1


# 8. Break and Continue

for i in range(1, 6):
    if i == 3:
        continue
    if i == 5:
        break
    print(i)


# 9. Lists

fruits = ["apple", "banana", "orange"]

print(fruits[0])
print(fruits[1:])

fruits.append("mango")
fruits.remove("banana")
fruits.sort()

print(fruits)


# 10. String Methods

message = "  Hello Python World  "

print(message.lower())
print(message.strip())
print(message.split())
print("-".join(["Hello", "Python"]))
print(message.replace("Python", "Programming"))
print("Python" in message)
