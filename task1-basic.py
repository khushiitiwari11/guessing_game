import random

def run_game():
    # objective : use the random module to generate a random number between 1 and 100
    secret_number = random.randint(1, 100)
    max_attempts = 10
    attempts = 0

    print("--- Welcome to the Number Guessing Game ---")
    print("I have generated a secret number between 1 and 100.")
    print(f"You have {max_attempts} attempts to guess the secret number.")

    # objective : Give the user no.of attempts to guess the number
    while attempts < max_attempts:
        try:
            guess = int(input(f"\nAttempt {attempts + 1}/{max_attempts}. Enter your guess: "))
            attempts += 1 

            if guess < 1 or guess > 100:
                print("Please guess a number between 1 and 100 range.")
                continue
            
            # objective : Provide appropriate feedback to the user based on their guess
            if guess < secret_number:
                print("Too low! Try a higher number.")
            elif guess > secret_number:
                print("Too high! Try a lower number.")
            else:
                # objective : Exit the game if the user guesses the number correctly
                print(f"\n*** Congratulations!!! You have guessed the secret number {secret_number} correctly in {attempts} attempts. ***")
                break 

        except ValueError:
            print("Invalid input. Please enter a valid or a whole number between the range of 1 to 100.")
            continue

    # objective : exit the game after a maximum number of attempts
    # We check if the attempts were used up without guessing correctly.
    if attempts >= max_attempts and guess != secret_number:
        print(f"\nGAME OVER! You have run out of attempts.")
        print(f"The secret number was {secret_number}. See you soon! GOODBYE!!")
if __name__ == "__main__":
    run_game()