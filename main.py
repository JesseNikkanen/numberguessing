# A number guessing game with three different levels:
# Easy: 1-10, (3 guesses)
# Intermediate: 1-100, (6 guesses)
# Hard: -1000-1000, (10 guesses)

from Game import *

def main():
    greetings = ['Hello', 'Howdy', 'Wassup'] # just messing with the random module
    print(f'{random.choice(greetings)}, this is a number guessing game!')
    level = input('Please choose the difficulty level: "easy", "intermediate" or "hard".\n').lower()

    while level != 'easy' and level != 'intermediate' and level != 'hard':
        print('You entered an incorrect input. Please try again.')
        level = input('Please choose the difficulty level: "easy", "intermediate" or "hard".\n').lower()

    match level:
        case 'easy':
            game = Game(0, 10, 3)
        case 'intermediate':
            game = Game(0, 100, 6)
        case 'hard':
            game = Game(-1000, 1000, 10)

    game.gameMain()

main()