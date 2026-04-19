from rps_game import play_rps
from dice_game import play_dice

def main():
    while True:
        print("\n===== Simple Game Menu =====")
        print("1. Rock-Paper-Scissors")
        print("2. Dice Roll Game")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            play_rps()
        elif choice == "2":
            play_dice()
        elif choice == "3":
            print("Thanks for playing!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
