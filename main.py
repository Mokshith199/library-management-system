import json
from datetime import datetime
books=[]

def load_data():
    file=open(r"D:\projects\project 2\Books.json","r")
    books=json.load(file)
    file.close()
    return books

books=load_data()

def save_data():
    file=open(r"D:\projects\project 2\Books.json","w")
    json.dump(books,file)
    file.close()

def add_book():
    book={}

    def id_input():
        while True:
            try:
                id=input("Enter the book id or want to exit type 'q': ").strip()
                if id=="":
                    print("input cannot be empty\n")
                    continue
                if id.lower()=="q":
                    return None
                id=int(id)
                check=True
                for i in books:
                    if i["id"]==id:
                        print("id already exist\n")
                        check=False
                        break
                if check==False:
                    continue
            except ValueError:
                print("input should only in numbers\n")
                continue
            return id
    id=id_input()
    if id is None:
        return
    book["id"]=id

    def name_input():
        while True:

            name=input("Enter the book name or want's to exit type 'q': ").strip()
            if name=="":
                print("input cannot be empty\n")
                continue
            if name.lower()=="q":
                return None
            check=True
            for i in books:
                if i["name"].strip().lower()==name.lower():
                    print("book already exist\n")
                    check=False
                    break
            if check==False:
                continue
            return name
    name=name_input()
    if name is None:
        return
    book["name"]=name

    def author_input():
        while True:
            author=input("Enter author name or want's to exit type 'q': ").strip()
            if author=="":
                print("input cannot be empty\n")
                continue
            if author.lower()=="q":
                return None
            return author
    author=author_input()
    if author is None:
        return
    book["author"]=author

    def year_input():
        current=datetime.now().year
        while True:
            try:
                book_year=input("Enter publication year of book or wants to exit type 'q': ").strip()
                if book_year=="":
                    print("input cannot be empty\n")
                    continue
                if book_year.lower()=="q":
                    return None
                book_year=int(book_year)

            except ValueError:
                print("The year should only in integer\n")
                continue
            if 999<book_year<=current:
                return book_year
            else:
                print("Please enter publication year correctly\n")
                continue
    book_year=year_input()
    if book_year is None:
        return
    book["year"]=book_year

    book["availability"]=True
    
    books.append(book)
    save_data()
        

def view_books():
    if not books:
        print("No books available")
        return
    for i in books:
        print("Book id: ",i["id"])
        print("Book name: ",i["name"])
        print("Author: ",i["author"])
        print("year of publication: ",i["year"])
        if i["availability"]==True:
            print("status: available")
        else:
            print("status: issued")
        print()
        

def search_book():
    if not books:
        print("No books available")
        return
    while True:
        print("===search using===")
        print("1.search by book id")
        print("2.search by book name")
        print("3.search by author")
        print("4.exit")

        try:
            choice=input("Please enter your choice between 1 and 4: ").strip()
            if not choice:
                print("input cannot be empty")
                continue
            choice=int(choice)
        except ValueError:
            print("input should only in integer")
            continue

        match choice:
            case 1:
                try:
                    inp=input("Enter the book id or to exit type 'q': ").strip()
                    print()
                    if not inp:
                        print("input cannot be empty\n")
                        continue
                    if inp.lower()=='q':
                        return
                    inp=int(inp)
                except ValueError:
                    print("input should only in integer\n")
                    continue
                check=True
                for i in books:
                    if i["id"]==inp:
                        check=False
                        print("Book id: ",i["id"])
                        print("Book name: ",i["name"])
                        print("Author: ",i["author"])
                        print("year of publication: ",i["year"])
                        if i["availability"]==True:
                            print("status: available")
                        else:
                            print("status: issued")
                        print()
                if check:
                    print("No book found with id")
            case 2:
                inp=input("Enter the book name or to exit type 'q': ").strip()
                print()
                if not inp:
                    print("input cannot be empty\n")
                    continue
                if inp.lower()=='q':
                    return
                check=True
                for i in books:
                    if i["name"].lower()==inp.lower():
                        check=False
                        print("Book id: ",i["id"])
                        print("Book name: ",i["name"])
                        print("Author: ",i["author"])
                        print("year of publication: ",i["year"])
                        if i["availability"]==True:
                            print("status: available")
                        else:
                            print("status: issued")
                        print()
                if check:
                    print("no book found with this book name\n")
            case 3:
                inp=input("Enter the author name or to exit type 'q': ").strip()
                print()
                if not inp:
                    print("input cannot be empty\n")
                    continue
                if inp.lower()=='q':
                    return
                check=True
                for i in books:
                    if i["author"].lower()==inp.lower():
                        check=False
                        print("Book id: ",i["id"])
                        print("Book name: ",i["name"])
                        print("Author: ",i["author"])
                        print("year of publication: ",i["year"])
                        if i["availability"]==True:
                            print("status: available")
                        else:
                            print("status: issued")
                        print()
                if check:
                    print("no book found with this author name\n")
            case 4:
                return
            case _:
                print("Please select you choice between 1 and 4\n")
                


def update_book():
    while True:
        try:
            id=input("Enter book id or to exit type 'q': ").strip()
            if not id:
                print("inpur cannot be empty\n")
                continue
            if id.lower()=='q':
                return
            id=int(id)
        except ValueError:
            print("input should only in integer\n")
            continue
        check=False
        for i in books:
            if i["id"]==id:
                check=True
                while True:
                    print("===To update===")
                    print("1.update book name\n2.update author\n3.update publication year\n4.exit")
                    try:
                        choice=input("select a number to update between 1 and 4: ")
                        if not choice:
                            print("input cannot be empty\n")
                            continue
                        choice=int(choice)
                    except ValueError:
                        print("input should only in integer\n")
                        continue
                    match choice:
                        case 1:
                            while True:
                                inp=input("Enter new book name or wants to exit type 'q': ").strip()
                                if not inp:
                                    print("input should not be empty\n")
                                    continue
                                if inp.lower()=='q':
                                    break
                                i["name"]=inp
                                print("sucessfully updated\n")
                                save_data()
                                break
                        case 2:
                            while True:
                                inp=input("Enter new author name or wants to exit type 'q': ").strip()
                                if not inp:
                                    print("input should not be empty\n")
                                    continue
                                if inp.lower()=='q':
                                    break
                                i["author"]=inp
                                print("sucessfully updated\n")
                                save_data()
                                break
                        case 3:
                            while True:
                                try:
                                    inp=input("Enter new publication year or wants to exit type 'q': ")
                                    if not inp:
                                        print("input should not be empty\n")
                                        continue
                                    if inp=='q':
                                        break
                                    inp=int(inp)
                                    current=datetime.now().year
                                    if 999<inp<=current:
                                        i["year"]=inp
                                        print("sucessfully updated\n")
                                        save_data()
                                        break
                                    else:
                                        print("please enter year correctly\n")
                                        continue
                                except ValueError:
                                    print("input should be only in integer\n")

                        case 4:
                            return
                        case _:
                            print("Please choose correct number between 1 and 4\n")
                            continue
        if not check:
            print("Id not found")

                            
                            
                        


def delete_book():
    while True:
        try:
            inp=input("Please enter the book id to delete or to exit type 'q': ").strip()
            if not inp:
                print("input should not be empty\n")
                continue
            if inp=='q':
                return
            inp=int(inp)
        except ValueError:
            print("Please enter id correctly\n")
            continue
        check=False
        for i in books:
            if i["id"]==inp:
                check=True
                while True:
                    confirmation=input("found\nare you sure wants to delete y/n: ").strip().lower()
                    if confirmation=='y'or confirmation=='yes':
                        books.remove(i)
                        print("sucessfully removed")
                        save_data()
                        return
                    elif confirmation=='n'or confirmation=='no':
                        return
                    else:
                        print("Please confirm correctly")
                        continue
        if not check:
            print("no book found with the id")
                    


def issue_book():
    while True:
        try:
            inp=input("Enter the book id or wants to exit type 'q': ").strip()
            if not inp:
                print("input cannot be empty\n")
                continue
            if inp.lower()=='q':
                return
            inp=int(inp)
        except ValueError:
            print("Please enter id correctly\n")
            continue
        check=False
        for i in books:
            if i["id"]==inp:
                check=True
                while True:
                    if i["availability"]==True:
                        confirmation=input("Found\ndo you want to issue the book y/n: ").strip().lower()
                        if confirmation=='y'or confirmation=='yes':
                            i["availability"]=False
                            print("Sucessfully issued")
                            save_data()
                            return
                        elif confirmation=='n' or confirmation=='no':
                            return
                        else:
                            print("Please confirm correctly")
                            continue
                    if i["availability"]==False:
                        print("Already issued")
                        return
        if not check:
            print("Book not found")
            return
                    
            
            

def return_book():
    while True:
        try:
            inp=input("Enter the book id or wants to exit type 'q': ")
            if not inp:
                print("input cannot be empty\n")
                continue
            if inp.lower()=='q':
                return
            inp=int(inp)
        except ValueError:
            print("Please enter the id correctly\n")
            continue
        check=False
        for i in books:
            if i["id"]==inp:
                check=True
                while True:
                    if i["availability"]==False:
                        confirmation=input("Found\ndo you want to return the book y/n: ").lower()
                        if confirmation=="y" or confirmation=="yes":
                            i["availability"]=True
                            print("Sucessfully returned\n")
                            save_data()
                            return
                        elif confirmation=="no" or confirmation=="n":
                            return
                        else:
                            print("Please confirm correctly\n")
                            continue
                    elif i["availability"]==True:
                        print("The book is already returned and ready to issue\n")
                        return
        if not check:
            print("Book not found")



def main():
    while True:
        print("\n===== Library Management System =====")
        print("1. Add book")
        print("2. view books")
        print("3. search book")
        print("4. update book")
        print("5. delete book")
        print("6. issue book")
        print("7. return book")
        print("8. exit\n")

        try:
            choice=input("Enter your choice: ").strip()

            if choice=="":
                print("input cannot be empty")
                continue
            choice=int(choice)
        except ValueError:
            print("Please enter only a number between 1 and 8")
            continue

        match choice:
            case 1:
                add_book()
            case 2:
                view_books()
            case 3:
                search_book()
            case 4:
                update_book()
            case 5:
                delete_book()
            case 6:
                issue_book()
            case 7:
                return_book()
            case 8:
                print("Thankyou")
                break
            case _:
                print("Please enter a choice between 1 and 8")


main()

print(books)