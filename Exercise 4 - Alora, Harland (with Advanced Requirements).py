"""
Output of Harland Alora
Introduction to Programming
Assessment #1 - Exercise 4: Primitive Quiz - 30 Marks
With Advanced Requirements
"""

# This exercise is a program that simply asks the capital of France, and shows if the entered answer is correct or wrong.
# The advanced version is more of a 'quiz', asking 10 countries instead of 1.
# Answers should be considered correct regardless of case.

print("The European Capitals Quiz!") # Introductory line that tells what the program is about.
print("Let's see how many you can get right! \n") # A simple message to engage the user.

# The following is a dictionary, I used this so the code would look clean; I won't have to type it again and again.
capitals = {
    "France": "Paris",
    "Germany": "Berlin",
    "Italy": "Rome",
    "Spain": "Madrid",
    "United Kingdom": "London",
    "Netherlands": "Amsterdam",
    "Belgium": "Brussels",
    "Sweden": "Stockholm",
    "Norway": "Oslo",
    "Poland": "Warsaw"
}

score = 0  # Since this is now a quiz, I have put this to keep track and indicate a score at the end.

# For loop to repeat again after each question, based on the dictionary list above.
for country, capital in capitals.items(): # Assigning each country to 'country' and its capital to 'capital'.
    answer = input("What is the capital of " + country + "? ") # Asking for user input and assigning it as 'answer'.

    # The following checks if the answer entered is correct (if) or wrong (else).
    if answer.strip().lower() == capital.lower(): # Uses == to evaluate, .strip to ignore any spaces, and .lower to ignore casing and evaluate string equally in lower case.
        print("Correct!\n")
        score += 1 # Keep tracks of the score.
    else:
        print("Incorrect! The correct answer is " + capital + ".\n") # I also used some emojis for this part to keep it looking good.

# The display message for the final result that the user got.
print("You got " + str(score) + " out of " + str(len(capitals)) + " correct!") # Shows the score the user got by calculating it over the list in the dictionary.
print("Thanks for playing!")
