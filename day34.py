#PRACTICE FILE-24-12-2025 -ARPAN SHANDILYA

# from abc import ABC, abstractmethod
# from datetime import date
#
# class MasterLibrary(ABC):
#
#     @abstractmethod   #Abstract Methods
#     def b_issue(self):
#         pass
#     @abstractmethod
#     def b_return(self):
#         pass
#
#     def greet(self):     #concrete method
#         pass
#
#
# class Library:
#       blist=[]
#
#
# class Book(Library):
#     def __init__(self, bid, bname, author):
#         self.__author = author # private attribute
#         self.bid = bid
#         self._bname = bname  #protected attribute
#
#
#     def add_book(self, bid, bname, author):
#         for i in Library.blist:
#             if i[0]==bid:
#                 print("Book ID Already Exists")
#             elif i[1]==bname:
#                 print("Book Name Already Exists")
#             else:
#                 book = [bid, bname,author]
#                 self.Library.blist.append(book)
#
#
#
#
#     def del_book(self, bid):
#         c=0
#         for i in Book.blist:
#             if i[0]==bid:
#                 Book.blist.remove(i)
#                 c+=1
#         if c>0:
#             print("Succesfully Deleted Book")
#         else:
#             print("Fail to Delete Book")
#
#     def show_books(self):
#         print("All books in List:")
#         for i in Book.blist:
#             print(f"Book ID= {i[0]} \t Book Name={i[1]} \t Book Author={i[2]}")
#
#
#
#
# class Staff_Library(MasterLibrary,Book):
#     def __init__(self,mid,mname,bid,bname,idate):
#        super().__init__(mid,mname,bid,bname)
#        self.idate = idate
#
#     @staticmethod
#     def greet():
#         print("Welcome to Staff Library")
#
#     def b_issue(self,bid,mid,mname):
#         Staff_Library.greet()
#         c=0
#         for i in Book.blist:
#             if i[0]==bid:
#                 idate=date.today()
#                 i.extend([mid,mname,idate])
#                 i.append(idate)
#                 c+=1
#         if c==0:
#             print("Book not Found")
#         else:
#             print("Book Issued")
#
#
#
#     def b_return(self,bid):
#         rdate =date.today()
#         dur=0
#         for i in Book.blist:
#             if len(i)==6:
#                 dur=i[5]-rdate
#                 i.pop(5)
#                 i.pop(4)
#                 i.pop(3)
#         if dur>7:
#             print(f"Collect Fine: ₹{dur*100}")
#         else:
#             print("Returned with no fine")
#
#
#
# class Student_Library(MasterLibrary,Book):
#     def __init__(self,mid,mname,bid,bname,idate):
#         super().__init__(mid,mname,bid,bname)
#         self.idate = idate
#
#     @staticmethod
#     def greet():
#         print("Welcome to Student Library")
#
#
#     def b_issue(self,bid,mid,mname):
#         Student_Library.greet()
#         c=0
#         for i in Book.blist:
#             if i[0]==bid:
#                 idate=date.today()
#                 i.extend([mid,mname,idate])
#                 c+=1
#         if c==0:
#             print("Book not Found")
#         else:
#             print("Book Issued")
#
#     @classmethod
#     def discount(cls,a):
#         return a*0.40
#
#     def b_return(self,bid):
#         rdate = date.today()
#         dur = 0
#         for i in Book.blist:
#             if len(i) == 6:
#                 dur = i[5] - rdate
#                 i.pop(5)
#                 i.pop(4)
#                 i.pop(3)
#         if dur > 7:
#             print(f"Collect Fine: ₹{dur * 100}")
#         else:
#             print("Returned with no fine")
#
#
# b1=Book(1001,"Banana","Arpan")
# b1.add_book(1002,"Apple","Vishnu")
# s1=Student_Library("S01","Harshit",1006,"Chronicles of Narnia",2025-12-20)
# s1.show_books()

# ---------------------------------------------------------------






