import random
print('Welcome to the Number Guessing Game!\n' \
'I am thinking of a number between 1 and 100.\n' \
'You have a set number of chances to guess the number depending on the difficulty chosen.\n' \
'Good Luck!')
chances = 0
difficulty = input('Please select the difficulty(enter the number):\n' \
'1. Easy (10 chances)\n' \
'2. Medium (5 chances)\n' \
'3. Hard (3 chances)\n' \
'\n' \
'\n' \
'Enter your choice: ')
try:
    difficulty = int(difficulty)
except ValueError:
    print('That is not a number')
else:
    if difficulty == 1:
        chances = 10
        print(f'You have chosen the Easy difficulty. You have {chances} chances to guess my number')
    if difficulty == 2:
        chances = 5
        print(f'You have chosen the Medium difficulty. You have {chances} chances to guess my number')
    if difficulty == 3:
        chances = 3
        print(f'You have chosen the Hard difficulty. You have {chances} chances to guess my number')
    if difficulty>3:
        print('Choose a difficulty from 1 to 3')
number = random.randint(1,100)
CurrentChance = 0
while CurrentChance<chances:
    guess = int(input('Enter your guess: '))
    CurrentChance+=1
    if guess<number:
        print(f'Incorrect! The number is greater than {guess}')
    if guess>number:
        print(f'Incorrect! The number is less than {guess}')
    if guess == number:
        print(f'Congratulations! You have guessed the number! It took you {CurrentChance} attempts to get it right!')
        break
    if CurrentChance==chances:
        print('You have failed the game. Maybe try an easier difficulty?')
        break

