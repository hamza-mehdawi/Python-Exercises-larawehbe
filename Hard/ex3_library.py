"""Exercise 3 - Library management system"""
"""Note : i do not know if this solutions meet the exact description of the exercise"""


class Book:
    def __init__(self, title, author, year, is_checked_out=False):
        self.title, self.author, self.year, self.is_checked_out = title, author, year, is_checked_out

    def checkout(self):
        self.is_checked_out = True

    def return_book(self):
        self.is_checked_out = False

    def __str__(self):
        return f"{self.title} by {self.author} (Checked out: {self.is_checked_out})"


class Library:
    def __init__(self):
        self.collection = []

    def add_book(self, book):
        self.collection.append(book)

    def list_books(self):
        for b in self.collection:
            print(b)

    def find_book(self, title):
        return next((b for b in self.collection if b.title.lower() == title.lower()), None)

    def available_books(self):
        for b in self.collection:
            if not b.is_checked_out:
                print(b)



if __name__ == "__main__":
    book1 = Book("1984", "George Orwell", 1949)
    book2 = Book("The Alchemist", "Paulo Coelho", 1988)

    library = Library()
    library.add_book(book1)
    library.add_book(book2)

    print("--- All books ---")
    library.list_books()

    book1.checkout()
    print("--- After checkout of 1984 ---")
    library.list_books()

    print("--- Find '1984' ---")
    found = library.find_book("1984")
    print(found)

    print("--- Available books ---")
    library.available_books()

    library = Library()
    library.add_book(Book("1984", "George Orwell", 1949))
    library.add_book(Book("The Alchemist", "Paulo Coelho", 1988))

    found = library.find_book("the alchemist")
    if found:
        found.checkout()

    library.list_books()
    library.available_books()