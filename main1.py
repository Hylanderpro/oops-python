#Question 1: Library Management System
#Concepts: Encapsulation + Classes and Objects
#Create a class Library with the following attributes:

#__book_name
#__author
#__available_copies

#Requirements:
#1. Create a constructor to initialize book details.
#2. Create a method borrow_book () that decreases available copies by 1.
#3. If no copies are available, display an appropriate message.
#4. Create a method return_book() that increases available copies by 1.
#5. Create a getter method to display available copies.
#6. Prevent direct modification of available copies.

class Library:
    def __init__(self, name, author, copies):
        self.__book_name = name
        self.__author = author
        self.__available_copies = copies

    def borrow_book(self):
        if self.__available_copies > 0:
            self.__available_copies -= 1
            print("Book borrowed")
        else:
            print("No copies available")

    def return_book(self):
        self.__available_copies += 1
        print("Book returned")

    def get_available_copies(self):
        return self.__available_copies


b = Library("Wings of Fire", "APJ Abdul Kalam", 9)

b.borrow_book()
b.borrow_book()
b.borrow_book()
b.return_book()

print("Available copies:", b.get_available_copies())
