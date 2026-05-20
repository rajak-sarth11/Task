class Book:
    def __init__(self, id, titile, author):
        self.book_id = id
        self.title = titile
        self.author = author
    

    def __str__(self):
                                                                    # Tumne __str__() ko manually call nahi kiya,
        return f"[{self.book_id}] {self.title} by {self.author}"  # lekin print(ob) ne automatically call kar diya. 
        # status = "Issued" if self.is_issued else "Available"

class Member:
    def __init__(self, id, name):
        self.name = name
        self.id   = id
        self.issued_date = []

    def __str__(self):
        return f"[{self.id}] {self.name}"    

class Library:
    def __init__(self):
        #data of books
        self.book   = []

        #data of member
        self.member = []
    
    #Add Book
    def add_book(self,book):
        self.book.append(book)    
        print("Book Added Successfully")

    #show available book    
    def show_book(self):
        for i in self.book:
            print(i)    
    
    #Add members
    def add_member(self, member):
        self.member.append(member) 
  
    # def show_member(self):
    #     for i in self.member:
    #         print(i)    


    def find_book(self,book_id):
        for i in self.book:
            if i.book_id == book_id:
                return i
        return None 

    def find_member(self,member_id):
        for i in self.member:
            self.id = member_id
            return i
        return None 
    




ob = Book(101, "Python", "Avinash")
print(ob) #print(str(ob))
library = Library()
library.add_book(Book(1,"Python Basics", "adarsh"))
library.add_book(Book(2,"Java", "Krishna"))
library.add_book(Book(3,"C++", "Jatin"))
library.show_book()
library.add_member(Member(101,"Sarth"))
library.add_member(Member(102,"Abhay"))
library.add_member(Member(103,"Bharat"))
# library.show_member()
p = library.find_book(2)
print(p)
m = library.find_member(103)
print(m)



