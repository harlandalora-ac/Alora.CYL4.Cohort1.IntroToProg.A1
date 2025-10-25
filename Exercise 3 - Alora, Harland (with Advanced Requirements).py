"""
Output of Harland Alora
Introduction to Programming
Assessment #1 - Exercise 3: Biography - 25 Marks
With Advanced Requirements
"""

# The 3rd exercise is a biography program that stores and prints user information (name, hometown, age) in a dictionary.

info = {} # First is initializing an empty dictionary to store the details.

# Next is we ask the user for their information. Since input() always returns a string, so no issue for name and hometown.
info["Name"] = input("Enter your full name: ") # Handles first + last name fine.
info["Hometown"] = input("Enter your hometown: ") # Hometown input for the user

# For age, we need to make sure it is an integer.
# We'll use a while loop with try-except to stop errors for iinputs like words / strings.
while True: # An infinite loop, as the condition is always set to true.
    try:
        info["Age"] = int(input("Enter your age: "))   # Convert the user input to integer.
        break  # Breaks the loop if conversion succeeds.
    except ValueError: # Loop continues if it encounters an error.
        print("Invalid input. Please enter a number for age!")

print("\nUser Information")
print(info["Name"], info["Hometown"], info["Age"], sep="\n") # Print all values on separate lines using one print() statement.
