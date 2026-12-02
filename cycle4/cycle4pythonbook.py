class Publisher:
    def __init__(self, name):
        self.name = name

    def display(self):
        print(f"Publisher      : {self.name}")


class Book(Publisher):
    def __init__(self, name, title, author):
        super().__init__(name)
        self.title = title
        self.author = author

    def display(self):
        super().display()
        print(f"Title          : {self.title}")
        print(f"Author         : {self.author}")


class Python(Book):
    def __init__(self, name, title, author, price, no_of_pages):
        super().__init__(name, title, author)
        self.price = price
        self.no_of_pages = no_of_pages

    def display(self):
        print("\n--- Python Book Information ---")
        super().display()
        print(f"Price          : ₹{self.price:.2f}")
        print(f"No. of Pages   : {self.no_of_pages}")


pub_name = input("Enter Publisher Name: ")
book_title = input("Enter Book Title: ")
book_author = input("Enter Author Name: ")
book_price = float(input("Enter Book Price: "))
book_pages = int(input("Enter Number of Pages: "))

py_book = Python(pub_name, book_title, book_author, book_price, book_pages)

py_book.display()
