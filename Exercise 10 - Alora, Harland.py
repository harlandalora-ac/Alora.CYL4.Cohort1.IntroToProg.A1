"""
Output of Harland Alora
Introduction to Programming
Assessment #1 - Exercise 10: Is it even? - 35 Marks
"""

# The last task exercose for this Assessment is just a simple program that detects if the entered number is even or odd.
# This has already been discussed in class with Ms. Lavanya, but not as a function.
# To make it reusable, I have modified it slightly as a function.

def even_or_odd(): # def is our keyword, while I have set even_or_odd as out function name.
    num = int(input("Enter a number: "))  # A user input to ask the user for a number.
    
    if (num % 2) == 0: # This one checks if the number is divisible by 2 using modulo or %.
        print("The number", num, "is an Even number.") # Prints the message if it is even.
    else:
        print("The number", num, "is an Odd number.") # If it isn't, and is instead odd, it says this.
        
even_or_odd() # So it is executed, I have called the function by its name.