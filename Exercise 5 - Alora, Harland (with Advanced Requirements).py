"""
Output of Harland Alora
Introduction to Programming
Assessment #1 - Exercise 5: Days of the Month - 30 Marks
With Advanced Requirements
"""

# This program shows info about how many days are in a chosen month entered by the user.
# It uses a dictionary to base month numbers (1–12) to their days.

days_in_month = { # This is a dictionary of months with their days.
    1: 31,   # January
    2: 28,   # February (I will adjust for leap year in the below)
    3: 31,   # March
    4: 30,   # April
    5: 31,   # May
    6: 30,   # June
    7: 31,   # July
    8: 31,   # August
    9: 30,   # September
    10: 31,  # October
    11: 30,  # November
    12: 31   # December
}

print("Days of the Month Calculator!")
month = int(input("Enter your month number (1–12): ")) # Ask for user input for the chosen month number.

if month in days_in_month: # Checks the user input, and shows the information if its valid.
    if month == 2: # If the month is February, or 2, it checks for leap year
        leap = input("Is it a leap year? (yes/no): ").lower()
        if leap == "yes":
            print("February has 29 days in a leap year.")
        else:
            print("February has 28 days.")
    else:
        print("Month " + str(month) + " has " + str(days_in_month[month]) + " days.")
else:
    print("Invalid month number! Please enter a number from 1 to 12.")
