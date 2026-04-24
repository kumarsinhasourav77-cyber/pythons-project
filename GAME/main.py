from services.game_services import play_game

print("===== GAME MENU =====")

while True:
    print("\n1. Play Game")
    print("2. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        play_game()
    elif choice == "2":
        break
    else:
        print("Invalid choice!")