class Library():
    def __init__(self,book_id, title, author, category, publication_year, total_quantity, available_quantity):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.category = category
        self.publication_year = publication_year
        self.total_quantity = total_quantity
        self.available_quantity = available_quantity
        
    def display_book(self):
        print("\n=======================================\n")
        print("Book ID : ",self.book_id)
        print("Title: ",self.title)
        print("Author: ",self.author)
        print("Category: ",self.category)
        print("Publication Year : ",self.publication_year)
        print("total_quantity: ",self.total_quantity)
        print("available_quantity: ",self.available_quantity)
        print("\n=======================================\n")
        
    def to_dict(self):
        return {
            "book_id" : self.book_id,
            "title" : self.title,
            "author" : self.author,
            "category" : self.category,
            "publication_year" : self.publication_year,
            "total_quantity" : self.total_quantity,
            "available_quantity" : self.available_quantity
        }
        
book1 = Library("B101", "Maths" , "Koteswar rao", "mathematics", 2000, 10,8)
book1.display_book()