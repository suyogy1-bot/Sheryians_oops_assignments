# 🏛️ Practice Assignment: The Library System
# Imagine you are building a system for a digital library.
# All items in the library have some common traits, but books and media files behave a bit differently.

class LibraryItem:
    def __init__(self, title, author, item_id):
        self.title = title
        self.author = author
        self.item_id = item_id
    
    def display_info(self):
        print(f"The details are {self.title}, {self.author}, {self.item_id}")


class Book(LibraryItem):
    def __init__(self, title, author, item_id, page_count):
        super().__init__(title, author, item_id)

        self.page_count = page_count

        print(f"Book added successfully with pages {self.page_count}")


class DigitalMedia(LibraryItem):
    def __init__(self, title, author, item_id, file_size):
        super().__init__(title, author, item_id)
    
        self.file_size = file_size

        if file_size > 50:
            print(f"Large file: Wi-Fi recommended for download.")
        else:
            print("Ready to download")


while True:

    print("press 1 for adding a Book")
    print("press 2 for Digital Media")
    print("press 0 to stop")

    choice = int(input("Enter your choice:- "))

    if choice == 0:
        print("Program stopped")
        break

    # if the user picks something other than 1, 2 or 0
    if choice != 1 and choice != 2:
        print("Invalid choice! Please try again.")
        continue # This sends the program back to the start of the loop
    
    Title = input("Enter the title of the book:- ")
    Author = input("Enter the author name:- ")
    Item_id = int(input("Enter the Item_id:- "))

    if choice == 1:
        Page_count = int(input("Enter the page count:- "))
        book1 = Book(Title,Author,Item_id,Page_count)
        book1.display_info()

    if choice == 2:
        File_size = int(input("Enter the file size:- "))
        book1 = DigitalMedia(Title,Author,Item_id,File_size)
        book1.display_info()

    




