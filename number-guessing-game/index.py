from ast import In
import random
attempts=7

def display_rules():
    print('Welcome to number gussing game!\n')
    print('I have selected a number btn 1 to 100 \n')
    print(f'you have {attempts} to guess it.\n')

def play_game(number, current_attempt=1): # explain what is def and how it works
# In Python, `def` is a keyword used to define a function. 
# When you define a function using `def`, you give it a name and specify any parameters it may take.
    if current_attempt > attempts:
        print('Game Over!')
        print('The game number was: ', number)
        return
    guess = input(f'attempt {current_attempt}/7 - enter your guess: ')

    try:
        guess = int(guess)
    except ValueError:
        print("Please enter a valid number.\n")
        return play_game(number, current_attempt)
    
    if guess < 1 or guess > 100:
        print("Please enter a number between 1 and 100.\n")
        return play_game(number, current_attempt)
# testing the following codes

    check_guess = lambda x, y: "correct" if x == y else (
        "low" if x < y else "high"
    )

    result = check_guess(guess, number)

    if result == "correct":
        print("\nCongratulations! You guessed the correct number!")
        print("You guessed it in", current_attempt, "attempt(s).")
        return

    if result == "low":
        print("Too Low! Try a higher number.\n")
    else:
        print("Too High! Try a lower number.\n")

    play_game(number, current_attempt + 1)


# Start the game
display_rules()

random_number = random.randint(1, 100)

play_game(random_number)
