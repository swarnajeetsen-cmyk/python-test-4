class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False

    def borrow(self):
        self.is_borrowed = True
        print("You have borrowed", self.title, "by", self.author)

    def return_book(self):
        self.is_borrowed = False
        print("You have returned", self.title, "to the library")


b1 = Book("Sherlock Holmes", "Arthur Conan Doyle")
b2 = Book("The Return of Sherlock Holmes", "Arthur Conan Doyle")
b3 = Book("Rich Dad Poor Dad", "IDK")
b4 = Book("Funk Book", "Swarnajeet Sen")

b1.borrow()
b3.borrow()
b1.return_book()
b4.borrow()
b4.return_book()

for b in (b1, b2, b3, b4):
    if b.is_borrowed:
        print(b.title, "is currently borrowed by someone")
    else:
        print(b.title, "is available in the library")
