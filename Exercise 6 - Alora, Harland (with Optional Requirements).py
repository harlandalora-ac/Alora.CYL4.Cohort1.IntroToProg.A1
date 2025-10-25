"""
Output of Harland Alora
Introduction to Programming
Assessment #1 - Exercise 6: Brute Force Attack - 30 Marks
With Optional Requirements
"""

# This is the 6th exercise that simulates a user log in using the password 12345.
# The program will use a while loop to check if the user entered the correct password or not.
# If the user has entered the wrong password, their attempts are counted to a max of 5 until it ends.

correct_password = "12345" # Setting that the correct password is 12345.
max_attempts = 5 # The maximum amount of attempts.
attempts = 0 # A counter to keep track of the attempts the user has tried.

print("Welcome to David Alora Bank!")
print("Please log in to see your financial information. \n")

while attempts < max_attempts: # A while loop to keep repeating until the attempts run out.
    password = input("Enter your password: ") # The user input for the password.
    
    if password == correct_password: # Checks using if, if the password entered is the same as the password we have set.
        print("Access Granted. Welcome!")
        break # Exiting and breaking the loop if the password if correct.
    else:
        attempts += 1 # Adding 1 to our attempt counter if the password entered is wrong.
        remaining = max_attempts - attempts # Calculating how many attempts are left for the user.
        
        if remaining > 0: # A nested if to monitor the number of attempts remaining.
            print("Incorrect password. You have " + str(remaining) + " attempts left. \n") # Displaying the message of how many attempts are left if wrong.
        else:
            print("Too many failed attempts. Access blocked! Authorities have been alerted.") # If all 5 attempts have been used, the program will display a message that the authorities have been alerted.