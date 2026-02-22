from library import Library


def main():
    library = Library()

    while True:
        print("\n=== Library Management System (Demo) ===")
        print("1. Add book")
        print("2. List books")
        print("3. Search books")
        print("4. Borrow book")
        print("5. Return book")
        print("6. Delete book")
        print("7. Exit")

        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            title = input("Enter book title: ")
            author = input("Enter author name: ")
            ok, message = library.add_book(title, author)
            print(message)

        elif choice == "2":
            print(library.list_books())

        elif choice == "3":
            keyword = input("Enter title/author keyword: ")
            print(library.search_books(keyword))

        elif choice == "4":
            title = input("Enter book title to borrow: ")
            borrower = input("Enter your name: ")
            ok, message = library.borrow_book(title, borrower)
            print(message)

        elif choice == "5":
            title = input("Enter book title to return: ")
            ok, message = library.return_book(title)
            print(message)

        elif choice == "6":
            title = input("Enter book title to delete: ")
            ok, message = library.delete_book(title)
            print(message)

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1-7.")


if __name__ == "__main__":
    main()

    