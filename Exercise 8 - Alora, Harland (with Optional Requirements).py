"""
Output of Harland Alora
Introduction to Programming
Assessment #1 - Exercise 8: Simple Search - 30 Marks
With Optional Requirements
"""

# This 8th exercise is just a simple one that searches for a specific name in a list.

names = ["Jake", "Zac", "Ian", "Ron", "Sam", "Dave"] # Initializing the list with names that have been given.
search_name = input("Enter the name you want to search for: ") # User input to search for the name they are looking for.

if search_name in names: # If else statement to see and look if the name is in the list or not.
    print(search_name + " was found in the list!") # Prints found if the name is in the list.
else:
    print("Error 404! " + search_name + " was not found in the list.") # Not found if the name entered is not in the list.
