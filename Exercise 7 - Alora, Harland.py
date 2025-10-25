"""
Output of Harland Alora
Introduction to Programming
Assessment #1 - Exercise 7: Some Counting - 20 Marks
"""

# The 7th task is just a simple program implementing what wass discussed during our class about loops.
# I will be using for loops, for the 5 counting tasks that have been given.
# My program will print all the counting tasks at the same time, but it has simple labels to clearly identify them.

print("Counting in Python using For loops \n")
print("a. Counting up from 0 to 50") # First task. Up from 0 to 50 increments of 1.
for i in range(0, 51, 1): # Starts from 0, end exclusive at 51 (stops at 50), increments of 1.
    print(i, end=" ") # Added end="" so the output will just have spaces instead of a new line.
print("\n")  # new line for separation for clear viewing.

print("b. Counting down from 50 to 0") # Second Task. Down from 50 to 0 decrements of 1.
for i in range(50, -1, -1): # Starts at 50, go down until -1 (so stop at 0), step by -1.
    print(i, end=" ")
print("\n")

print("c. Counting up from 30 to 50") # Third Task. Up from 30 to 50 increments of 1.
for i in range(30, 51, 1): # Starts at 30, ends at 51 (stop at 50), increments of 1.
    print(i, end=" ")
print("\n")

print("d. Counting down from 50 to 10 (step 2)") # Fourth Task. Down from 50 to 10 decrements of 2.
for i in range(50, 9, -2): # Starts from 50 to 9 (stops at 10), decrements of -2.
    print(i, end=" ")
print("\n")

print("e. Counting up from 100 to 200 (step 5)") # Fifth Task. Up from 100 to 200 increments of 5.
for i in range(100, 201, 5): # Satrts at 100 to 201 (stop at 200), increments of 5.
    print(i, end=" ")
print("\n")
