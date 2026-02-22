import json
import os


class Library:
    def __init__(self, data_file="data/books.json"):
        self.data_file = data_file
        self.books = self._load_books()

    def _load_books(self):
        if not os.path.exists(self.data_file):
            os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
            with open(self.data_file, "w", encoding="utf-8") as f:
                json.dump([], f, indent=2)
            return []

        try:
            with open(self.data_file, "r", encoding="utf-8") as f:
                data = json.load(f)
                return data if isinstance(data, list) else []
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def _save_books(self):
        with open(self.data_file, "w", encoding="utf-8") as f:
            json.dump(self.books, f, indent=2)

    def add_book(self, title, author):
        title = title.strip()
        author = author.strip()

        if not title or not author:
            return False, "Title and author cannot be empty."

        # avoid duplicates (same title + author)
        for book in self.books:
            if (
                book["title"].lower() == title.lower()
                and book["author"].lower() == author.lower()
            ):
                return False, "This book already exists."

        self.books.append(
            {
                "title": title,
                "author": author,
                "available": True,
                "borrowed_by": None,
            }
        )
        self._save_books()
        return True, f"Book '{title}' added successfully."

    def list_books(self):
        if not self.books:
            return "No books found."

        lines = ["\nLibrary Books:"]
        for i, book in enumerate(self.books, start=1):
            status = "Available" if book["available"] else f"Borrowed by {book['borrowed_by']}"
            lines.append(f"{i}. {book['title']} by {book['author']} [{status}]")
        return "\n".join(lines)

    def search_books(self, keyword):
        keyword = keyword.strip().lower()
        if not keyword:
            return "Please enter a search keyword."

        matches = []
        for i, book in enumerate(self.books, start=1):
            if keyword in book["title"].lower() or keyword in book["author"].lower():
                status = "Available" if book["available"] else f"Borrowed by {book['borrowed_by']}"
                matches.append(f"{i}. {book['title']} by {book['author']} [{status}]")

        if not matches:
            return "No matching books found."

        return "\n".join(["\nSearch Results:"] + matches)

    def borrow_book(self, title, borrower_name):
        title = title.strip()
        borrower_name = borrower_name.strip()

        if not title or not borrower_name:
            return False, "Title and borrower name cannot be empty."

        for book in self.books:
            if book["title"].lower() == title.lower():
                if not book["available"]:
                    return False, f"'{book['title']}' is already borrowed."

                book["available"] = False
                book["borrowed_by"] = borrower_name
                self._save_books()
                return True, f"'{book['title']}' borrowed successfully by {borrower_name}."

        return False, "Book not found."

    def delete_book(self, title):
        title = title.strip()
        if not title:
            return False, "Title cannot be empty."

        for i, book in enumerate(self.books):
            if book["title"].lower() == title.lower():
                if not book["available"]:
                    return False, f"Cannot delete '{book['title']}' because it is currently borrowed."

                deleted_title = book["title"]
                del self.books[i]
                self._save_books()
                return True, f"Book '{deleted_title}' deleted successfully."

        return False, "Book not found."

    def return_book(self, title):
        title = title.strip()
        if not title:
            return False, "Title cannot be empty."

        for book in self.books:
            if book["title"].lower() == title.lower():
                if book["available"]:
                    return False, f"'{book['title']}' is already available in library."

                borrower = book["borrowed_by"]
                book["available"] = True
                book["borrowed_by"] = None
                self._save_books()
                return True, f"'{book['title']}' returned successfully (previously borrowed by {borrower})."

        return False, "Book not found."
    