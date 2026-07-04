# Game class is implemented here
import random 

class Game():
    def __init__(self, lowerbound: int, upperbound: int, guess_numb: int) -> None:
        self.lowerbound = lowerbound
        self.upperbound = upperbound
        self.guess_numb = guess_numb
        
        self.guesslist = []
        random.seed() # not must have in this situation
        self.correct_numb = random.randint(lowerbound, upperbound)
        #print(f'The correct number is {self.correct_numb}.')
        

    def getGuesses(self) -> list:
        return self.guesslist

    def gameMain(self) -> None:
        correct_guess = True
        while self.guess_numb > 0 and correct_guess:
            print(f'You have {self.guess_numb} guesses left.')
            guess = int(input(f'Write a number between {self.lowerbound} and {self.upperbound}:\n'))
            if guess < self.lowerbound or guess > self.upperbound:
                print("The number you entered is out of range. Please try again.")
                guess = int(input(f'Write a number between {self.lower} and {self.upper}:\n'))
            elif guess == self.correct_numb:
                print('Wow well done! Good game and welcome back later.')
                correct_guess = False
            else:
                if guess < self.correct_numb:
                    print("Higher...")
                    self.guesslist.append(guess)
                else:
                    print("Smaller...")
                    self.guesslist.append(guess)
                print(f'Your guesses so far: {self.guesslist}.')
                self.guess_numb -= 1
        if correct_guess == True:
            print('It looks like you already used all your guesses. Better luck next time.')

        
