from file_handler import save_books, load_books
from book import Library
from datetime import datetime

books_data = load_books()

def get_valid_book_id():
    while True:
        book_id = input("Enter Bookd ID: ").strip()
        
        if not book_id:
            print("\nThis field should not be empty!\n")
            continue
        
        
        if not book_id.startswith("BK"):
            print("\n Please Enter Valid Book Id\n")
            continue
        
        for book in books_data:
            if book.book_id == book_id:
                print("\nBook Already Exist !\n")
                break
        else:
            return book_id
            
            
def get_valid_text(prompt):
    while True:
        text = input(prompt).strip()
        
        if not text:
            print("\nThis field should not be empty\n")
            continue
        return text
    
def get_valid_year():
    while True:
        try:
            year = int(input("Enter Pulication Year"))
            
            yearr = str(year)
            
            if len(yearr) < 4 or len(yearr) > 4:
                print("\nPlease Enter a valid year !\n")
                continue
                
            if year == 0:
                print("\nPlease Enter a valid year !\n")
                continue
        
            if year > datetime.now().year:
                print("\nPlease Enter a valid publication year !\n")
                continue
                            
            return year
            
        except ValueError:
         print("\nPlease enter a numerical value !\n")    

def get_valid_quantity():
    while True:
        try:
            quantity = int(input("Enter Quantity: "))
            
            if quantity <= 0:
                print("\n Quantity must be greater than zero\n")
                continue
            return quantity
    
        except ValueError:
            print("\nPlease enter a numerical value !\n")
        
def add_book():
    
    print("\n====================================================\n")
    book_id = get_valid_book_id()
    title = get_valid_text("Enter Title: ")
    author = get_valid_text("Enter Author: ")
    category = get_valid_text("Enter Category: ")
    publication_year = get_valid_year()
    total_quantity = get_valid_quantity()
    available_quantity = total_quantity
    print("\n====================================================\n")

    book1 = Library(book_id,title,author,category,publication_year,total_quantity, available_quantity)
    books_data.append(book1)
    save_books(books_data)
    
    print("\n Book Added Successfullyy\n")
    
    print("\n")
    book1.display_book()
    print("\n")
    
def view_books():
    
    if not books_data:
        print("\n No Books Found in Library!\n")
    else:
        for book in books_data:
            print("\n========================================\n")
            book.display_book()
            print("\n========================================\n")

def search_book():
    
    search_id = input("Enter Book Id").strip()
    
    for book in books_data:
        if book.book_id == search_id:
            print("\n Book Found !\n")
            print("\n=======================================\n")
            book.display_book()
            break
    else:
        print("\n Book not found \n")
            
def update_book():
    
    search_id = input("Enter Book Id: ").strip()
    
    for book in books_data:
        if book.book_id == search_id:
            
            print("\n Book Found \n")
            
            book.display_book()
            
            while True:
                try:
                    print("\n 1. Title\n 2. Author\n 3. Category\n 4. Publication Year\n 5. total_quantity\n 6. available_quantity\n")
                    
                    choice = int(input("Enter choice between (1 to 6): ").strip())

                    
                    if choice not in range(1,7):
                        print("\n Please Select value betweeen 1 to 6\n")
                        continue
                    break
                
                except ValueError:
                    print("\n Please Enter numerical value\n")
        
            if choice == 1:
                book.title = get_valid_text("Enter Title: ")
            elif choice == 2:
                book.author = get_valid_text("Enter Author: ")
            elif choice == 3:
                book.category = get_valid_text("Enter Category: ")
            elif choice == 4:
                book.publication_year = get_valid_year()
            elif choice == 5:
                while True:
                        try:
                            quantity = int(input("Enter Quantity: "))
                            
                            if quantity <= 0:
                                print("\n Quantity must be greater than zero\n")
                                continue
                            
                            if quantity < book.available_quantity:
                                print("\n Total Quantity cannot be less than Available Quantity \n")
                                continue
                            
                            book.total_quantity = quantity
                            break
                    
                        except ValueError:
                            print("\nPlease enter a numerical value !\n")
                        
            elif choice == 6:
                while True:
                        try:
                            quantity = int(input("Enter Quantity: "))
                            
                            if quantity < 0:
                                print("\n Quantity must be greater than zero\n")
                                continue
                            
                            if quantity > book.total_quantity:
                                print("\nAvailable Quantity cannot be greater than Total Quantity \n")
                                continue
                            
                            book.available_quantity =  quantity
                            break
                    
                        except ValueError:
                            print("\nPlease enter a numerical value !\n")
                
                
            
            save_books(books_data)
            print("\n Book Updated Succesfully !\n")
            break
    else:
        print("\n Book doesn't Found !\n")      

def delete_book():
    search_id = input("Enter Book Id: ").strip()
    
    for book in books_data:
        if book.book_id == search_id:
            book.display_book()
            
                    
            while True: 

                confirmation = input("You are sure ! you want to delete the book ? (yes / no): ").lower().strip()
    
                if confirmation == "yes":
                    books_data.remove(book)
                    save_books(books_data)
                    print("\n Book Deleted Successfully \n")
                    return 
                elif confirmation == "no":
                    return 
                else:
                    print("\n Please Enter 'yes' or 'no' !\n")

    else:
        print("\n Book not found !\n")
            
def borrow_book():
    
    search_id = input("Enter Book Id: ").strip()

    for book in books_data:
        if book.book_id == search_id:
            print("\n Book Found !\n")
            print("\n=======================================\n")
            book.display_book()
            if book.available_quantity > 0:
                print(f"\nAvailable Copies: {book.available_quantity}")
                book.available_quantity -= 1
                save_books(books_data)
                print("\nThanks for Borrowing the Book\n")
                print(f"Remaining Copies: {book.available_quantity}")
            else:
                print("\n 0 Copies Left\n")
                
            break
    else:
        print("\n Book not found \n")
        
        
def return_book():
    
    search_id = input("Enter Book ID: ").strip()
    
    for book in books_data:
        if book.book_id == search_id:
            print("\n Book Found !\n")
            print("\n=======================================\n")
            book.display_book()
            if book.available_quantity < book.total_quantity:
                book.available_quantity += 1
                save_books(books_data)
                print("\nThanks for Returning the Book \n")
            else:
                print("\nYou cannot return more than the total Copies\n")
            break
    else:
        print("\n Book not found \n")
        
    
    
    
    
    
    
    
                
            

            
            
            
            
            
                    
            
    