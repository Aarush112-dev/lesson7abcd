#Write a Python program that prompts the user to input an integer and raises a ValueError exception if the input is not a valid integer.

try:
    q = int(input("Input an integer: "))
except ValueError:
    print("This is not a valid integer")

#Write a Python program that prompts the user to inlkput two numbers 
#and raises a ValueError exception if the inputs are not numerical.

try:
    q = int(input("Input a number: "))
    q = int(input("Input a number: "))
except ValueError:
    print("This is not a number")

#Write a Python program that executes a list operation and 
#handles an AttributeError exception if the attribute does not exist.

try:
    list = [0,1,2]
    list.add(3)
except AttributeError:
    print("Attribute does not exist")

#Write a Python program to handle a ZeroDivisionError exception when dividing a number by zero.

try:
    a = 5*3-6//0
except ZeroDivisionError:
    print("Cannot divide by zero")