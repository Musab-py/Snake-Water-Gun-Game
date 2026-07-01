import random

# List of possible choices
computer_options = ["S", "W", "G"]

# Randomly select the computer's choice
computer_choice = random.choice(computer_options)

# Get the user's choice
user_choice = input("Enter your choice (S = Snake, W = Water, G = Gun): ").upper()

# Dictionary to display full names
names = {
    "S": "Snake",
    "W": "Water",
    "G": "Gun"
}

# Check for valid input
if user_choice not in computer_options:
    print("Invalid choice! Please enter S, W, or G.")
else:
    print("\nYour choice:", names[user_choice])
    print("Computer's choice:", names[computer_choice])

    # Determine the winner
    if user_choice == computer_choice:
        print("\nIt's a Draw!")

    elif (
        (user_choice == "S" and computer_choice == "W") or
        (user_choice == "W" and computer_choice == "G") or
        (user_choice == "G" and computer_choice == "S")
    ):
        print("\n You Win!")

    else:
        print("\n Computer Wins!")