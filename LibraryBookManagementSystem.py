class Book:
    
    def __init__(self, title, author, isbn, copies=1):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.total_copies = copies
        self.available_copies = copies
        self.borrowed_by = []
    
    def borrow_book(self, borrower_name):
        try:
            if not borrower_name or borrower_name.strip() == "":
                raise ValueError("Borrower name cannot be empty")
            
            if self.available_copies <= 0:
                print(f"\n❌ Sorry! '{self.title}' is currently not available.")
                print(f"   All {self.total_copies} copies are borrowed out.")
                return False
            
            self.available_copies -= 1
            self.borrowed_by.append(borrower_name)
            print(f"\n✅ Success! '{self.title}' has been borrowed by {borrower_name}")
            print(f"   Available copies: {self.available_copies}/{self.total_copies}")
            return True
            
        except ValueError as e:
            print(f"\n❌ Error: {e}")
            return False
        except Exception as e:
            print(f"\n❌ Unexpected error occurred: {e}")
            return False
    
    def return_book(self, borrower_name):
        try:
            if not borrower_name or borrower_name.strip() == "":
                raise ValueError("Borrower name cannot be empty")
            
            if borrower_name not in self.borrowed_by:
                raise ValueError(f"{borrower_name} has not borrowed this book")
            
            if self.available_copies >= self.total_copies:
                raise RuntimeError("All copies are already returned")
            
            self.available_copies += 1
            self.borrowed_by.remove(borrower_name)
            print(f"\n✅ Thank you! '{self.title}' has been returned by {borrower_name}")
            print(f"   Available copies: {self.available_copies}/{self.total_copies}")
            return True
            
        except ValueError as e:
            print(f"\n❌ Error: {e}")
            return False
        except RuntimeError as e:
            print(f"\n❌ Error: {e}")
            return False
        except Exception as e:
            print(f"\n❌ Unexpected error occurred: {e}")
            return False
    
    def display_info(self):
        print("\n" + "="*50)
        print(f"📚 Book Information")
        print("="*50)
        print(f"Title:              {self.title}")
        print(f"Author:             {self.author}")
        print(f"ISBN:               {self.isbn}")
        print(f"Total Copies:       {self.total_copies}")
        print(f"Available Copies:   {self.available_copies}")
        print(f"Borrowed Copies:    {self.total_copies - self.available_copies}")
        if self.borrowed_by:
            print(f"Borrowed by:        {', '.join(self.borrowed_by)}")
        print("="*50)


class Library:
    
    def __init__(self, name):
        self.name = name
        self.books = []
    
    def add_book(self, book):
        try:
            if not isinstance(book, Book):
                raise TypeError("Only Book objects can be added to the library")
            
            self.books.append(book)
            print(f"\n✅ '{book.title}' has been added to {self.name}")
            
        except TypeError as e:
            print(f"\n❌ Error: {e}")
        except Exception as e:
            print(f"\n❌ Unexpected error: {e}")
    
    def find_book(self, title):
        try:
            if not title or title.strip() == "":
                raise ValueError("Book title cannot be empty")
            
            for book in self.books:
                if book.title.lower() == title.lower():
                    return book
            
            print(f"\n❌ Book '{title}' not found in {self.name}")
            return None
            
        except ValueError as e:
            print(f"\n❌ Error: {e}")
            return None
        except Exception as e:
            print(f"\n❌ Unexpected error: {e}")
            return None
    
    def display_all_books(self):
        if not self.books:
            print(f"\n📚 {self.name} has no books yet.")
            return
        
        print(f"\n{'='*70}")
        print(f"📚 {self.name} - Book Collection")
        print(f"{'='*70}")
        print(f"{'Title':<30} {'Author':<20} {'Available':<10}")
        print(f"{'-'*70}")
        
        for book in self.books:
            availability = f"{book.available_copies}/{book.total_copies}"
            print(f"{book.title:<30} {book.author:<20} {availability:<10}")
        
        print(f"{'='*70}")


def get_valid_integer(prompt, min_value=1):
    while True:
        try:
            value = input(prompt)
            num = int(value)
            
            if num < min_value:
                raise ValueError(f"Please enter a number >= {min_value}")
            
            return num
            
        except ValueError as e:
            if "invalid literal" in str(e):
                print(f"❌ Invalid input! Please enter a valid number.")
            else:
                print(f"❌ {e}")
        except Exception as e:
            print(f"❌ Unexpected error: {e}")


def main():
    print("\n" + "="*70)
    print("📚 WELCOME TO THE LIBRARY BOOK MANAGEMENT SYSTEM 📚")
    print("="*70)
    
    try:
        library_name = input("\nEnter the name of your library: ").strip()
        if not library_name:
            library_name = "Default Library"
            print(f"Using default name: {library_name}")
        
        library = Library(library_name)
        
    except Exception as e:
        print(f"❌ Error creating library: {e}")
        return
    
    while True:
        print("\n" + "="*70)
        print("MAIN MENU")
        print("="*70)
        print("1. Add a new book to the library")
        print("2. Display all books")
        print("3. Borrow a book")
        print("4. Return a book")
        print("5. View book details")
        print("6. Exit")
        print("="*70)
        
        try:
            choice = input("\nEnter your choice (1-6): ").strip()
            
            if choice == "1":
                print("\n--- Add New Book ---")
                title = input("Enter book title: ").strip()
                author = input("Enter author name: ").strip()
                isbn = input("Enter ISBN: ").strip()
                copies = get_valid_integer("Enter number of copies: ", 1)
                
                if title and author and isbn:
                    book = Book(title, author, isbn, copies)
                    library.add_book(book)
                else:
                    print("❌ Error: Title, author, and ISBN cannot be empty!")
            
            elif choice == "2":
                library.display_all_books()
            
            elif choice == "3":
                print("\n--- Borrow a Book ---")
                title = input("Enter the title of the book to borrow: ").strip()
                book = library.find_book(title)
                
                if book:
                    borrower = input("Enter your name: ").strip()
                    book.borrow_book(borrower)
            
            elif choice == "4":
                print("\n--- Return a Book ---")
                title = input("Enter the title of the book to return: ").strip()
                book = library.find_book(title)
                
                if book:
                    borrower = input("Enter your name: ").strip()
                    book.return_book(borrower)
            
            elif choice == "5":
                print("\n--- View Book Details ---")
                title = input("Enter the title of the book: ").strip()
                book = library.find_book(title)
                
                if book:
                    book.display_info()
            
            elif choice == "6":
                print("\n" + "="*70)
                print("Thank you for using the Library Management System!")
                print("Goodbye! 📚")
                print("="*70 + "\n")
                break
            
            else:
                print("❌ Invalid choice! Please enter a number between 1 and 6.")
        
        except KeyboardInterrupt:
            print("\n\n⚠️  Program interrupted by user.")
            print("Exiting gracefully... Goodbye! 📚\n")
            break
        except Exception as e:
            print(f"\n❌ An unexpected error occurred: {e}")
            print("Please try again.")


if __name__ == "__main__":
    main()