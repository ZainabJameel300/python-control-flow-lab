# Exercise 1: Vowel or Consonant
#
# Write a Python function named `check_letter` that determines if a given letter
# is a vowel or a consonant.
#
# Requirements:
# - The function should prompt the user to enter a letter (a-z or A-Z) and determine its type.
# - It should handle both uppercase and lowercase letters.
# - If the letter is a vowel (a, e, i, o, u), print: "The letter x is a vowel."
# - If the letter is a consonant, print: "The letter x is a consonant."
# - Replace 'x' with the actual letter entered by the user.
#
# Hints:
# - Use the `input()` function to capture user input.
# - Utilize the `in` operator to check for vowels.
# - Ensure to provide feedback for non-alphabetical or invalid entries.

def check_letter():
    letter = input('Enter a letter to be checked:').lower()
    if letter in ['a','e','i','o','u'] :
        print(f'The letter {letter} is a vowel')
    else:
        print(f'The letter {letter} is a consonant ')
    # Your control flow logic goes here

# Call the function
check_letter()


# Exercise 2: Old enough to vote?
#
# Write a Python function named `check_voting_eligibility` that determines if a user is old enough to vote.
# Fill in the logic to perform the eligibility check inside the function.
#
# Function Details:
# - Prompt the user to input their age: "Please enter your age: "
# - Validate the input to ensure the age is a possible value (no negative numbers).
# - Determine if the user is eligible to vote. Set a variable for the voting age.
# - Print a message indicating whether the user is eligible to vote based on the entered age.
#
# Hints:
# - Use the `input()` function to capture the user's age.
# - Use `int()` to convert the input to an integer. Ensure to handle any conversion errors gracefully.
# - Use a conditional statement to check if the age meets the minimum voting age requirement.

def check_voting_eligibility():
    age = int(input('Please Enter your age:'))
    if age <= 0 :
        print('Not Valid Age')
    elif age >= 20:
        print ('You can vote')
    else:
        print('You cannot vote')

# Call the function
check_voting_eligibility()


# Exercise 3: Calculate Dog Years
#
# Write a Python function named `calculate_dog_years` that calculates a dog's age in dog years.
# Fill in the logic to perform the calculation inside the function.
#
# Function Details:
# - Prompt the user to enter a dog's age: "Input a dog's age: "
# - Calculate the dog's age in dog years:
#      - The first two years of the dog's life count as 10 dog years each.
#      - Each subsequent year counts as 7 dog years.
# - Print the calculated age: "The dog's age in dog years is xx."
# - Replace 'xx' with the calculated dog years.
#
# Hints:
# - Use the `input()` function to capture user input.
# - Convert the string input to an integer using `int()`.
# - Apply conditional logic to perform the correct age calculation based on the dog's age.

def calculate_dog_years():
    dog_age = int(input('Please Enter Dog age:'))
    if dog_age <= 0 :
        print('Not a valid age')
    elif dog_age == 1 or dog_age == 2:
        dog_age*=10
        print(f"The dog's age in dogs years is {dog_age}")
    else: 
        dog_age= 20 +(dog_age- 2) * 7
        print(f"The dog's age in dogs years is {dog_age}")

# Call the function
calculate_dog_years()

# Exercise 4: Weather Advice
#
# Write a Python script named `weather_advice` that provides clothing advice based on weather conditions.
#
# Requirements:
# - The script should prompt the user to enter if it is cold (yes/no).
# - Then, ask if it is raining (yes/no).
# - Use logical operators to determine clothing advice:
#   - If it is cold AND raining, print "Wear a waterproof coat."
#   - If it is cold BUT NOT raining, print "Wear a warm coat."
#   - If it is NOT cold but raining, print "Carry an umbrella."
#   - If it is NOT cold AND NOT raining, print "Wear light clothing."
#
# Hints:
# - Use logical operators (`AND`, `OR`, `NOT`) in your if statements to handle multiple conditions.

def weather_advice():
    is_it_cold = input('Is it cold?(yes/no) :').lower()
    is_it_raining = input('Is it Raining? (yes/no) :').lower()

    if is_it_cold =='yes' and is_it_raining== 'yes':
        print('Wear a waterproof coat')
    elif is_it_cold =='yes' and is_it_raining == 'no':
        print('Wear a warm coat.') 
    elif is_it_cold =='no' and is_it_raining == 'yes':
        print('Carry an umbrella.')
    elif is_it_cold == 'no' and is_it_raining== 'no':
        print('Wear light clothing')
    else:
        print("Error")


# Call the function
weather_advice()

# Exercise 5: What's the Season?
#
# Write a Python function named `determine_season` that figures out the season based on the entered date.
#
# Requirements:
# - The function should first prompt the user to enter the month (as three characters): "Enter the month of the year (Jan - Dec):"
# - Then, the function should prompt the user to enter the day of the month: "Enter the day of the month:"
# - Determine the current season based on the date:
#      - Dec 21 - Mar 19: Winter
#      - Mar 20 - Jun 20: Spring
#      - Jun 21 - Sep 21: Summer
#      - Sep 22 - Dec 20: Fall
# - Print the season for the entered date in the format: "<Mmm> <dd> is in <season>."
#
# Hints:
# - Use 'in' to check if a string is in a list or tuple.
# - Adjust the season based on the day of the month when needed.
# - Ensure to validate input formats and handle unexpected inputs gracefully.

def determine_season():
    month = input('Enter the month of the year (Jan - Dec):').lower()
    day = int(input('Enter the day of the month:'))

    if (month in ['jan', 'feb']) or (month == 'dec' and day in range(21, 32)) or (month == 'mar' and day in range(1, 20)):
        print(f'{month.title()} {day} is in Winter.')

    elif (month in ['apr', 'may']) or (month == 'mar' and day in range(20, 32)) or (month == 'jun' and day in range(1, 21)):
        print(f'{month.title()} {day} is in Spring.')

    elif (month in ['jul', 'aug']) or (month == 'jun' and day in range(21, 31)) or (month == 'sep' and day in range(1, 22)):
        print(f'{month.title()} {day} is in Summer.')

    elif (month in ['oct', 'nov']) or (month == 'sep' and day in range(22, 31)) or (month == 'dec' and day in range(1, 21)):
        print(f'{month.title()} {day} is in Fall.')

    else:
        print('Invalid Date Format')


determine_season()

# Exercise 6: Number Guessing Game
#
# Write a Python function named `guess_number` that allows a user to guess a predetermined number within a range.
#
# Requirements:
# - Set a fixed number as the target for guessing (e.g., 42).
# - Prompt the user to guess a number within a range (e.g., 1 to 100).
# - Allow the user to guess up to five times.
# - After each guess, use conditional statements with AND, OR, and NOT to give the user hints like:
#   - "Guess is too low" or "Guess is too high."
#   - "Last chance!" when they are on their fifth guess.
# - Print "Congratulations, you guessed correctly!" if they guess the number.
# - Print "Sorry, you failed to guess the number in five attempts." if they do not succeed.
#
# Hints:
# - Use a for loop with a range to limit guesses to five.
# - Use logical AND, OR, and NOT to check conditions and provide appropriate feedback.

def guess_number():
    num = 42
    user_num = int(input('Please enter a number from 1 to 100'))
    if not user_num in range(1,101) :
        print('Number is not in the range')
        user_num = int(input('Please enter a number from 1 to 100'))

    for i in range(1,6) : 
     if user_num > num:
        print('Guess is too high')
        user_num = int(input('Please Enter again ...'))
     elif user_num < num:
        print('Guess is too low')
        user_num = int(input('Please Enter again ...'))
     elif i == 5 :
         print('you are on your last chance')
     elif (num == user_num):
         print('Conguratltions you guessed correctly!')
     elif (num != user_num):
         print('Poor Luck :(, please do try again')  

# Call the function
guess_number()
