"""
Output of Harland Alora
Introduction to Programming
Assessment #1 - Exercise 2: Simple Sums - 15 Marks
"""

# The second exercise involves assigning integers 8 and 10 to variables then showing their sum.
# To make it better, instead of us assigning the integers in code, let's use user input.

print("The Addition Calculator!")  # A title so the user knows what the program is about.

addend_1 = int(input("Enter your first number: "))  # Asks for the first number, then stores it as an integer.
addend_2 = int(input("Enter your second number: "))  # Same thing for the second number, asks then stores as int.

sum_result = addend_1 + addend_2  # Calculate and stores the sum of both numbers entered.

print("The sum of the two numbers is", sum_result,".")  # Display the result using print.
