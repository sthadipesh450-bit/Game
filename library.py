class Library:
    def __init__(self):
        # Some books are already added
        self.books = [
            {"name": "Python Basics", "author": "John Smith", "available": True},
            {"name": "Java Programming", "author": "James Gosling", "available": True},
            {"name": "Database System", "author": "Ramakrishnan", "available": True}
        ]

    # Add a book
    def add_book(self):
        name = input("Enter book name: ")
        author = input("Enter author name: ")

        book = {
            "name": name,
            "author": author,
            "available": True
        }

        self.books.append(book)
        print("Book added successfully!")

    # Display books
    def display_books(self):
        if len(self.books) == 0:
            print("No books available.")
        else:
            print("\n--- All Books ---")

            for book in self.books:
                print("Book:", book["name"])
                print("Author:", book["author"])

                if book["available"]:
                    print("Status: Available")
                else:
                    print("Status: Borrowed")

                print("----------------")

    # Search book
    def search_book(self):
        name = input("Enter book name: ")

        for book in self.books:
            if book["name"].lower() == name.lower():
                print("Book Found!")
                print("Book:", book["name"])
                print("Author:", book["author"])
                return

        print("Book not found.")

    # Borrow book
    def borrow_book(self):
        name = input("Enter book name: ")

        for book in self.books:
            if book["name"].lower() == name.lower():

                if book["available"]:
                    book["available"] = False
                    print("Book borrowed successfully!")
                else:
                    print("Book is already borrowed.")

                return

        print("Book not found.")

    # Return book
    def return_book(self):
        name = input("Enter book name: ")

        for book in self.books:
            if book["name"].lower() == name.lower():

                if not book["available"]:
                    book["available"] = True
                    print("Book returned successfully!")
                else:
                    print("Book is already available.")

                return

        print("Book not found.")

    # Update book
    def update_book(self):
        name = input("Enter book name to update: ")

        for book in self.books:
            if book["name"].lower() == name.lower():

                new_name = input("Enter new book name: ")
                new_author = input("Enter new author name: ")

                book["name"] = new_name
                book["author"] = new_author

                print("Book updated successfully!")
                return

        print("Book not found.")

    # Delete book
    def delete_book(self):
        name = input("Enter book name to delete: ")

        for book in self.books:
            if book["name"].lower() == name.lower():
                self.books.remove(book)
                print("Book deleted successfully!")
                return

        print("Book not found.")


# Create library object
library = Library()


# Main Menu
while True:

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Search Book")
    print("4. Borrow Book")
    print("5. Return Book")
    print("6. Update Book")
    print("7. Delete Book")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        library.add_book()

    elif choice == "2":
        library.display_books()

    elif choice == "3":
        library.search_book()

    elif choice == "4":
        library.borrow_book()

    elif choice == "5":
        library.return_book()

    elif choice == "6":
        library.update_book()

    elif choice == "7":
        library.delete_book()

    elif choice == "8":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")