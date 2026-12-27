#Library Management System (OOP)
#Add/remove books, issue/return books.

class Library:
    def __init__(self):
        self.books = {
            101: {
                "name" : "Python Programming",
                "author" : "John",
                "available" : True
            },

            102:{
                "name" : "Java",
                "author" : "java sundar",
                "available" : False
            }
        }

    def add(self):
        books = self.books
        id = int(input("Enter Book id : "))
        if id in books:
            print("Already available")
        else:
            name = input("Enter book name : ")
            author = input("Enter author name : ")
            books[id] = {"name":name,"author":author,"available":True}
            print("\nBook has added succcessfully...")

    def remove(self):
        books = self.books
        id = int(input("Enter Book id : "))
        if id in books:
            if books[id]["available"] == False:
                print("\nThe Book has been issued, Cannot delete now...")
            else:
                del books[id]
                print("Book has removed successfully....")
        else:
            print("\nNo such book available!!!")

    def issue(self):
        books = self.books
        id = int(input("Enter book id : "))
        if id in books:
            if books[id]["available"]:
                books[id]["available"] = False
                print("Book has issued successfully...")
            else:
                print("\nThe book is not available in this moment!!!")
        else:
            print("\nNo such book available!!!")

    def return_book(self):
        books = self.books
        id = int(input("Enter book id : "))
        if id in books:
            if books[id]["available"] == False:
                books[id]["available"] = True 
                print("Book has returned successfully...")
            else:
                print("This book is already available!")
        else:
            print("\nNo such book available!!!")

    def display_books(self):
        print("======Library Books=====")
        books = self.books
        if not books:
            print("No books available...")
            return
        else:
            for id in books:
                print("Book id :", id)
                print("Book name :",books[id]["name"])
                print("Author name :",books[id]["author"])
                status = "Available" if books[id]["available"] else "Issued"
                print("Status :",status)
                print("----------------------------")
    

def main():
    print("=====Library management system=====")
    obj = Library()
    while True:
        print("1.Add book\n2.Remove book\n3.Issue book\n4.Return book\n5.Display books\n6.Exit")

        choice = int(input("Enter Choice : "))

        match choice:
            case 1:
                obj.add()
            case 2:
                obj.remove()
            case 3:
                obj.issue()
            case 4:
                obj.return_book()
            case 5:
                obj.display_books()
            case 6:
                print("EXITING.....")
                break
            case _:
                print("Invalid choice...")
main()