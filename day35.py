#Practice File-ARPAN SHANDILYA- 25-12-2025

from abc import ABC, abstractmethod
from datetime import date

class MasterLibrary(ABC):   #Abrstraction

    @abstractmethod
    def b_issue(self):
        pass
    @abstractmethod
    def b_return(self):
        pass

    def greet(self):  #Concrete Method
        pass


class Library:
    blist=[]

    @staticmethod
    def display_menu():
        print("---------------------------------------")
        print("LIBRARY MANAGEMENT SYSTEM")
        print()
        print("1. Add Book")
        print("2. Delete Book")
        print("3. Show All Books")
        print("4. Issue Book (Student)")
        print("5. Return Book (Student)")
        print("6. Issue Book (Staff)")
        print("7. Return Book (Staff)")
        print("8. Calculate Student Discount")
        print("9. Exit")
        print()


class Book(Library):      #Single Inheritrance
    def __init__(self, bid, bname, author):
        self.__author = author #Private Atribute
        self.bid = bid
        self._bname = bname  #Protected Attribute


    def add_book(self, bid, bname, author):
        for i in Library.blist:
            if i[0]==bid:
                print("Book ID Already Exists")
                return
            elif i[1]==bname:
                print("Book Name Already Exists")
                return
        book = [bid, bname, author]
        Library.blist.append(book)
        print(f"Book '{bname}' added successfully")


    def del_book(self,bid):
        c=0
        for i in Library.blist:
            if i[0]==bid:
                Library.blist.remove(i)
                c+=1
        if c>0:
            print("Succesfully Deleted Book ")
        else:
            print("Failed to Delete Book")

    def show_books(self):
        if len(Library.blist) == 0:
            print("No books in library")
            return
        print("All books in List:")
        print()
        for i in Library.blist:
            if len(i) == 3:
                print(f"Book ID= {i[0]} \t Book Name={i[1]} \t Book Author={i[2]}")
            else:
                print(f"Book ID= {i[0]} \t Book Name={i[1]} \t Book Author={i[2]} \t Issued to: {i[3]} ")
        print()



class Staff_Library(MasterLibrary, Book):
    def __init__(self, mid, mname, bid, bname, idate):
        Book.__init__(self, bid, bname, mname)
        self.mid = mid
        self.mname = mname
        self.idate = idate

    @staticmethod
    def greet():
        print("Welcome to Staff Library")

    def b_issue(self, bid, mid, mname):
        Staff_Library.greet()
        c=0
        for i in Library.blist:
            if i[0]==bid:
                if len(i) > 3:
                    print("Book already issued")
                    return
                idate=date.today()
                i.extend([mid, mname, idate])
                c+=1
        if c==0:
            print("Book not Found")
        else:
            print("Book Issued to Staff")


    def b_return(self, bid):
        rdate = date.today()
        dur=0
        for i in Library.blist:
            if len(i)==6:
                if i[0]==bid:
                    dur = (i[5] - rdate).days
                    i.pop(5)
                    i.pop(4)
                    i.pop(3)
                    break
        if dur > 7:
            print(f"Collect Fine: ₹{dur*100}")
        else:
            print("Returned with no fine")


class Student_Library(MasterLibrary, Book):      #Multiple Inheritance
    def __init__(self, mid, mname, bid, bname, idate):
        Book.__init__(self, bid, bname, mname)
        self.mid = mid
        self.mname = mname
        self.idate = idate

    @staticmethod
    def greet():
        print("Welcome to Student Library")

    def b_issue(self, bid, mid, mname):
        Student_Library.greet()
        c=0
        for i in Library.blist:
            if i[0]==bid:
                if len(i) > 3:
                    print("Book already issued!")
                    return
                idate=date.today()
                i.extend([mid, mname, idate])
                c+=1
        if c==0:
            print("Book not Found")
        else:
            print("Book Issued to Student")

    @classmethod
    def discount(cls, a):
        discount_amount = a*0.40
        final_amount = a - discount_amount
        print(f"Original Fine: ₹{a}")
        print(f"Student Discount (40%): ₹{discount_amount}")
        print(f"Final Amount: ₹{final_amount}")
        return final_amount

    def b_return(self, bid):
        rdate = date.today()
        dur=0
        for i in Library.blist:
            if len(i) == 6:
                if i[0]==bid:
                    dur=(i[5] - rdate).days
                    i.pop(5)
                    i.pop(4)
                    i.pop(3)
                    break
        if dur > 7:
            fine = dur * 100
            print(f"Fine Amount: ₹{fine}")
            Student_Library.discount(fine)
        else:
            print("Returned with no fine")


class LibrarySystem:
    def __init__(self):
        self.book = Book(0, "", "")
        self.student = Student_Library("", "", 0, "", date.today())
        self.staff = Staff_Library("", "", 0, "", date.today())

    def run(self):
        while True:
            Library.display_menu()
            choice = input("Enter your choice (1-9): ")

            if choice == '1':
                bid = int(input("Enter Book ID: "))
                bname = input("Enter Book Name: ")
                author = input("Enter Author Name: ")
                self.book.add_book(bid, bname, author)

            elif choice == '2':
                bid = int(input("Enter Book ID to delete: "))
                self.book.del_book(bid)

            elif choice == '3':
                self.book.show_books()

            elif choice == '4':
                bid = int(input("Enter Book ID to issue: "))
                mid = input("Enter Student ID: ")
                mname = input("Enter Student Name: ")
                self.student.b_issue(bid, mid, mname)

            elif choice == '5':
                bid = int(input("Enter Book ID to return: "))
                self.student.b_return(bid)

            elif choice == '6':
                bid = int(input("Enter Book ID to issue: "))
                mid = input("Enter Staff ID: ")
                mname = input("Enter Staff Name: ")
                self.staff.b_issue(bid, mid, mname)

            elif choice == '7':
                bid = int(input("Enter Book ID to return: "))
                self.staff.b_return(bid)

            elif choice == '8':
                fine = float(input("Enter Fine Amount: "))
                Student_Library.discount(fine)

            elif choice == '9':
                print("Thank You")
                break

            else:
                print("Invalid choice -Please try again.")

system1=LibrarySystem()
system1.run()