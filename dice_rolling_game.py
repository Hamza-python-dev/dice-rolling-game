import random

def roll_dice():
    return random.randint(1, 6), random.randint(1, 6)

def main():
    print("🎲 Welcome to the Dice Rolling Game 🎲\n")
    
    roll_count = 0  

    while True:
        choice = input("Roll the dice? (yes/no): ").strip().lower()
        
        if choice == 'yes':
            dice1, dice2 = roll_dice()
            total = dice1 + dice2
            roll_count += 1

            print(f"You rolled: {dice1} and {dice2} (Total: {total})\n")
        
        elif choice == 'no':
            print(f"Thanks for playing! You rolled the dice {roll_count} times.")
            break
        
        else:
            print("Invalid choice! Please type 'yes' or 'no'.\n")

if __name__ == "__main__":
    main()
