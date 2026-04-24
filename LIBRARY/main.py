from services.library_services import display_books, issue_book, return_book

while True:
    print("\n1. Show Books")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        display_books()
    elif choice == "2":
        issue_book()
    elif choice == "3":
        return_book()
    elif choice == "4":
        break
    else:
        print("Invalid choice")