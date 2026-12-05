"""
Practice dictionaries, sets, loops, and string methods.
    Library dictionary:
    Menu options:
    
    Features:
        Add new book (Available)
        Borrow → Borrowed
        Return → Available
        Show all books + statistics
        Exit
"""
import os

library = {
    "Python101": "Available",
    "DataScience": "Available",
    "Algorithms": "Available"
}
menu_options = {
    "1": "Add Book",
    "2": "Borrow Book",
    "3": "Return Book",
    "4": "View All Books",
    "5": "Exit"
}

# Begin the main loop for the library management system
while True:
    # Clear the console (optional, depending on your environment)
    os.system('cls' if os.name == 'nt' else 'clear')

    # Display the menu options
    print("\nLibrary Management System Menu:")
    for key, value in menu_options.items():
        print(f"{key}. {value}")

    # Get user input for menu selection
    choice = input("Please select an option (1-5): ")

    if choice == "1":
        # Add new book
        new_book = input("Enter the name of the book to add: ")
        if new_book in library:
            print(f"{new_book} already exists in the library.")
        else:
            library[new_book] = "Available"
            print(f"{new_book} has been added to the library.")
            

    elif choice == "2":
        # Borrow a book
        borrow_book = input("Enter the name of the book to borrow: ")
        if borrow_book in library and library[borrow_book] == "Available":
            library[borrow_book] = "Borrowed"
            print(f"You have borrowed {borrow_book}.")
        elif borrow_book in library:
            print(f"{borrow_book} is currently borrowed.")
        else:
            print(f"{borrow_book} does not exist in the library.")

    elif choice == "3":
        # Return a book
        return_book = input("Enter the name of the book to return: ")
        if return_book in library and library[return_book] == "Borrowed":
            library[return_book] = "Available"
            print(f"You have returned {return_book}.")
        elif return_book in library:
            print(f"{return_book} was not borrowed.")
        else:
            print(f"{return_book} does not exist in the library.")

    elif choice == "4":
        # View all books and statistics
        print("\nLibrary Books:")
        for book, status in library.items():
            print(f"{book}: {status}")
        
        total_books = len(library)
        available_books = sum(1 for status in library.values() if status == "Available")
        borrowed_books = total_books - available_books
        
        print(f"\nTotal books: {total_books}")
        print(f"Available books: {available_books}")
        print(f"Borrowed books: {borrowed_books}")

    elif choice == "5":
        # Exit the program
        print("Exiting the Library Management System. Goodbye!")
        break

    else:
        # Handle invalid menu selection
        print("Invalid option. Please select a valid option (1-5).")

    input("\nPress Enter to continue...")  # Pause before clearing the screen for the next iteration