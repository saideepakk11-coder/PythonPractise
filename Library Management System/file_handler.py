import json
from book import Library

def save_books(books):
    with open("books.json", "w") as file:
        books_data = [book.to_dict() for book in books]
        json.dump(books_data, file, indent=4)
        
def load_books():
    books_list = []
    
    try:
        with open("books.json", "r") as file:
            books_data =json.load(file)
            
            for book in books_data:
                book = Library(
                    book["book_id"],
                    book["title"],
                    book["author"],
                    book["category"],
                    book["publication_year"],
                    book["total_quantity"],
                    book["available_quantity"]
                )
                
                books_list.append(books_data)
    except FileNotFoundError:
        pass
    
    return books_list