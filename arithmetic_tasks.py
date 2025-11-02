# Sum, Difference, Product And Division with user input
x = input("Enter First Number: ")
x=int(x)
y= input("Enter Second Number: ")
y=int(y)
print("Sum", y+x)
print("Difference", x-y)
print("Product", x*y)
print("Division", x/y)
print("Power", x**y)

#Avg by taking 3 numbers

num1=input("Enter your first number: ")
num1 = int(num1)
num2=input("Enter your second number: ")
num2 = int(num2)
num3=input("Enter your second number: ")
num3 = int(num3)
print("Avg", (num1+num2+num3)/3)

#Calculating Interest
principal = input("Enter Principal ")
principal = int(principal)

time = input("Enter time ")
time = int(time)

rate = input("Enter rate ")
rate = int(rate)

print("Interest:", (principal*rate*time)/100)

#Calculating radius
radius = input("Enter the radius ")
radius = int(radius)

print("Radius: ", 3.14*(radius**2))

#Swapping two variables without 3rd one

number1 = int(input("Enter First Number "))
number2 = int(input("Enter Second number "))
number1 = number1+number2
print(number1)
number2 = number1-number2
print(number2)
number1 = number1-number2
print(number1)

print("First Number After Swap ",number1, "Second number after swap ", number2)

