class Library:
    # Constructor to initialize book details
    def __init__(self, book_name, author, available=True):
        self.book_name = book_name
        self.author = author
        self.available = available

    # Method to check out a book
    def checkout(self):
        if self.available:
            self.available = False
            print(f"Book '{self.book_name}' has been checked out.")
        else:
            print(f"Book '{self.book_name}' is not available.")

    # Method to return a book
    def return_book(self):
        self.available = True
        print(f"Book '{self.book_name}' has been returned.")

    # Method to display book details
    def display(self):
        status = "Available" if self.available else "Not Available"
        print(f"Book: {self.book_name}, Author: {self.author}, Status: {status}")


# Creating objects
book1 = Library("Python Basics", "John Smith")
book2 = Library("Data Science", "Alice Brown", False)

# Display books
book1.display()
book2.display()

# Checkout and return operations
book1.checkout()
book1.display()

book2.return_book()
book2.display()


# ----------output-------
# Book: Python Basics, Author: John Smith, Status: Available
# Book: Data Science, Author: Alice Brown, Status: Not Available
# Book 'Python Basics' has been checked out.
# Book: Python Basics, Author: John Smith, Status: Not Available
# Book 'Data Science' has been returned.
# Book: Data Science, Author: Alice Brown, Status: Available