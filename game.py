import random

CHOICES = ["rock", "paper", "scissors"]

RULES = {
    "rock":     {"scissors": "Rock crushes Scissors"},
    "paper":    {"rock":     "Paper covers Rock"},
    "scissors": {"paper":    "Scissors cuts Paper"}
}

def get_computer_choice():
    return random.choice(CHOICES)

def get_winner(player, computer):
    if player == computer:
        return "tie", "It's a tie! 🤝"
    elif computer in RULES[player]:
        return "player", f"You win! 🎉 {RULES[player][computer]}"
    else:
        return "computer", f"Computer wins! 💻 {RULES[computer][player]}"

def display_score(player_score, computer_score, ties):
    print(f"\n📊 Score → You: {player_score}  |  Computer: {computer_score}  |  Ties: {ties}")
    print("-" * 45)

def main():
    print("\n✊ 🖐 ✌️  Welcome to Rock Paper Scissors!")
    print("=" * 45)

    player_score   = 0
    computer_score = 0
    ties           = 0

    while True:
        print("\nChoices: rock | paper | scissors | quit")
        player = input("Your choice: ").strip().lower()

        if player == "quit":
            print("\n👋 Thanks for playing!")
            display_score(player_score, computer_score, ties)
            print("🏆 Game Over!\n")
            break

        if player not in CHOICES:
            print("⚠️  Invalid choice! Please type rock, paper, scissors or quit.")
            continue

        computer = get_computer_choice()
        print(f"\n🤜 You chose     : {player.capitalize()}")
        print(f"🤖 Computer chose: {computer.capitalize()}")

        result, message = get_winner(player, computer)
        print(f"➡️  {message}")

        if result == "player":
            player_score += 1
        elif result == "computer":
            computer_score += 1
        else:
            ties += 1

        display_score(player_score, computer_score, ties)

if __name__ == "__main__":
    main()