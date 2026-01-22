books = {}

def add_book():
    book_id = input("Enter Book ID: ")
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")
    year = input("Enter Year Published: ")

    books[book_id] = {
        "title": title,
        "author": author,
        "year": year
    }
    print("Book added successfully.\n")

def view_books():
    if not books:
        print("No books in the library.\n")
        return

    for book_id, details in books.items():
        print(f"Book ID: {book_id}")
        print(f"Title: {details['title']}")
        print(f"Author: {details['author']}")
        print(f"Year: {details['year']}\n")

def update_book():
    book_id = input("Enter Book ID to update: ")
    if book_id in books:
        books[book_id]["title"] = input("Enter new title: ")
        books[book_id]["author"] = input("Enter new author: ")
        books[book_id]["year"] = input("Enter new year: ")
        print("Book updated successfully.\n")
    else:
        print("Book not found.\n")

def delete_book():
    book_id = input("Enter Book ID to delete: ")
    if book_id in books:
        del books[book_id]
        print("Book deleted successfully.\n")
    else:
        print("Book not found.\n")

def library_menu():
    while True:
        print("LIBRARY MANAGEMENT SYSTEM")
        print("1. Add Book")
        print("2. View Books")
        print("3. Update Book")
        print("4. Delete Book")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            update_book()
        elif choice == "4":
            delete_book()
        elif choice == "5":
            print("Exiting Library System.")
            break
        else:
            print("Invalid choice.\n")

library_menu()
