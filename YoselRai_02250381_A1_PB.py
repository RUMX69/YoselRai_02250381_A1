import random

def guess_number_game():
    """
    Guess Number Game
    The computer thinks of a number between 1-100 and the user tries to guess it.
    User can type 'quit' at any time to exit the game.
    """
    print("\n" + "="*150)
    print("Welcome to the Guess Number Game!")
    print("I'm thinking of a number between 1 and 100...")
    print("="*150)
    
    while True:
        secret_number = random.randint(1, 100)
        attempts = 0
        print("Try to guess the number! (Type 'quit' to exit at any time)")

        while True:
            user_input = input(f"\nAttempt {attempts + 1} - Enter your guess: ").strip().lower()
            if user_input == 'quit':
                print("You chose to quit the game. Goodbye!")
                return
            try:
                guess = int(user_input)
                if guess < 1 or guess > 100:
                    print("Please enter a number between 1 and 100.")
                    continue
                attempts += 1
                if guess == secret_number:
                    print(f"🎉 Congratulations! You guessed the number in {attempts} attempts!")
                    break
                elif guess < secret_number:
                    print("📈 Too low! Try a higher number.")
                else:
                    print("📉 Too high! Try a lower number.")
            except ValueError:
                print("Error: Please enter a valid number or type 'quit' to exit.")

        play_again = input("Would you like to play again? (y/n): ").strip().lower()
        if play_again != 'y':
            print("Thanks for playing Guess Number Game!")
            break

def rock_paper_scissors_game():
    """
    Rock Paper Scissors Game
    User plays against the computer in multiple rounds.
    """
    print("\n" + "="*150)
    print("Welcome to Rock Paper Scissors!")
    print("="*150)
    
    choices = ["rock", "paper", "scissors"]
    user_wins = 0
    computer_wins = 0
    ties = 0
    
    while True:
        print(f"\nScore - You: {user_wins} | Computer: {computer_wins} | Ties: {ties}")
        print("\nChoose: rock, paper, or scissors")
        print("Or type 'quit' to exit the game")
        
        user_choice = input("Your choice: ").strip().lower()
        
        if user_choice == 'quit':
            break
            
        if user_choice not in choices:
            print("Invalid choice! Please choose rock, paper, or scissors.")
            continue
        
        computer_choice = random.choice(choices)
        print(f"Computer chose: {computer_choice}")
        
        if user_choice == computer_choice:
            print("🤝 It's a tie!")
            ties += 1
        elif (user_choice == "rock" and computer_choice == "scissors") or \
             (user_choice == "paper" and computer_choice == "rock") or \
             (user_choice == "scissors" and computer_choice == "paper"):
            print("🎉 You win this round!")
            user_wins += 1
        else:
            print("💻 Computer wins this round!")
            computer_wins += 1
        
        play_again = input("\nPlay another round? (y/n): ").strip().lower()
        if play_again != 'y':
            break
    
    print(f"\n🏁 Final Score - You: {user_wins} | Computer: {computer_wins} | Ties: {ties}")
    if user_wins > computer_wins:
        print("🎊 You won the game! Congratulations!")
    elif computer_wins > user_wins:
        print("🤖 Computer won the game. Better luck next time!")
    else:
        print("⚖️ The game ended in a tie!")
    
    print("Thanks for playing Rock Paper Scissors!")

def display_game_menu():
    """Displays the games menu"""
    print("\n" + "="*150)
    print("Select a game (1-3):")
    print("1. Guess Number Game")
    print("2. Rock Paper Scissors Game")
    print("3. Exit program")
    print("="*150)

def main():
    """Main program loop for games"""
    print("Welcome to the Games Collection!!!!")
    
    while True:
        display_game_menu()
        
        try:
            choice = int(input("Enter your choice: "))
            if choice == 1:
                guess_number_game()
            elif choice == 2:
                rock_paper_scissors_game()
            elif choice == 3:
                print("Thank you for playing! Goodbye!")
                break
            else:
                print("Error: Please enter a number between 1 and 3.")
        except ValueError:
            print("Error:  Please enter a valid number.")

if __name__ == "__main__":
    main()