from book import Book

book = Book("Fluent Python", "Luciano Ramalho", 2)
print(book.describe())
book.borrow()
print(book.describe())
