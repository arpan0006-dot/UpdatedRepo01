#PRACTICE FILE-ARPAN SHANDILYA-10-12-2025
# class Employee:
#     company="Tek Pyramid"
#     def __init__(self,name,salary,doj,city):
#         self.name=name
#         self.salary=salary
#         self.doj=doj
#         self.city=city
#
#
#
#     def updatesal(self,salary):
#         self.salary=salary
#     def updatecity(self,city):
#         self.city=city
#     def updatename(self,name):
#         self.name=name
#     def updatedoj(self,doj):
#         self.doj=doj
#
#     def details(self):
#         print(f"Name of Employee :{self.name}")
#         print(f"Salary of Employee $:{self.salary}")
#         print(f"Date Of Joining :{self.doj}")
#         print(f"City of Employee :{self.city}")
#         print(f"Company :{self.company}")
#
#
# emp1=Employee("Arpan Shandilya",2603000,"01-Feb-2026","Noida")
# emp1.details()
# emp1.updatesal(65000000)
# emp1.updatecity("Amsterdam")
# emp1.updatedoj("01-Jul-2026")
# emp1.details()

# class Person:
#     nationality="Indian"
#     count=0
#     def __init__(self, name,age,city):
#         self.name = name
#         self.age = age
#         self.city = city
#
#     @classmethod
#     def personcount(cls,con):
#         Person.count=con
#         return Person.count
#
#     def detail(self):
#         print(f"Name: {self.name}, Age: {self.age}, City: {self.city}, Nationality :{self.nationality}")
#
#     @staticmethod
#     def censusyear(year):
#         print(f"Year of this data is {year}")
#
# person1=Person("Raju",27,"Noida")
# person2=Person("Monu",25,"Pune")
# person3=Person("Sonu",28,"Puri")
# person4=Person("Golu",22,"Goa")
# person1.detail()
# person2.detail()
# person3.detail()
# person4.detail()
# Person.personcount(4)
# print(Person.personcount)
# Person.censusyear(2020)

# class Bank:
#     name_of_bank="Bank Of Noida"
#     account_no=100000
#     intrest=0.02
#     def __init__(self,name,balance,city,open_date):
#         self.name=name
#         self.balance=balance
#         self.city=city
#         self.open_date=open_date
#
#     @classmethod
#     def account(cls):
#         number=Bank.account_no+1
#         Bank.account_no+=1
#         return number
#
#     def calin(self):
#         new = Bank.intrest*self.balance
#         return new
#
#
#
#
#     @staticmethod
#     def Welcomenote():
#         print("Welcome to Bank Of Noida")
#
#     def detail(self):
#         print(f"Bank Name :{self.name_of_bank} \n Account Holder Name :{self.name} \n Account Number :{Bank.account()} \n Account Balance :{self.balance} >Intrest on Balance :{Bank.calin(self)}\n Account Holder City :{self.city}")
#
#
# c1=Bank("Arpan",1000,"Noida","01-02-2024")
# Bank.Welcomenote()
# c1.detail()
# c2=Bank("Rajesh",5000,"Pune","08-11-2024")
# c2.detail()
#

#
# class Book:
#
#
#     def __init__(self, title, author, price):
#         self.title = title
#         self.author = author
#         self.price = price
#
#     def apply_discount(self, discount_percent):
#         discount_amount = self.price * (discount_percent / 100)
#         discounted_price = self.price - discount_amount
#         return discounted_price
#
#     def display_book_info(self):
#         print(f"Title: {self.title}")
#         print(f"Author: {self.author}")
#         print(f"Price: Rs{self.price}")
#
#     def get_price_after_discount(self, discount_percent):
#         discounted_price = self.apply_discount(discount_percent)
#         original_price = self.price
#         savings = original_price - discounted_price
#
#         print(f" Book: {self.title}")
#         print(f"Original Price: Rs{original_price}")
#         print(f"Discount: {discount_percent}%")
#         print(f"Savings: Rs{savings:}")
#         print(f"Final Price: Rs{discounted_price:}")
#
#         return discounted_price
#
#
# book1 = Book("Python Programming", "Guido van Rossum", 500)
# book1.display_book_info()
# book1.get_price_after_discount(10)
#
# book2 = Book("Data Science Handbook", "Jake VanderPlas", 800)
# book2.display_book_info()
# book2.get_price_after_discount(20)
#
#
class BankAccount:

    def __init__(self, account_holder, initial_balance=0):
        self.account_holder = account_holder
        self.balance = initial_balance


    def deposit(self, amount):
        if amount <= 0:
            print(f"Error: Deposit amount must be positive")
            return False

        self.balance += amount
        print(f"Successfully deposited Rs{amount}")
        print(f"Current Balance: Rs{self.balance}")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print(f"Error: Withdrawal amount must be positive")
            return False

        if amount > self.balance:
            print("Insufficient balance")
            print(f"Available Balance: Rs{self.balance}")
            return False

        self.balance-=amount
        print(f" Successfully withdrawn Rs{amount}")
        print(f"Current Balance: Rs{self.balance}")
        return True

    def check_balance(self):
        print(f"\n--- Account Balance ---")
        print(f"Account Holder: {self.account_holder}")
        print(f"Current Balance: Rs{self.balance}")
        return self.balance


account1 = BankAccount("Arpan Shandilya", 5000000)

account1.deposit(20000000)
account1.withdraw(1500000)
account1.deposit(300000000)
account1.withdraw(5000000)
account1.check_balance()


account2 = BankAccount("Meera Sharma", 1000005)

account2.deposit(50000)
account2.withdraw(30000000)
account2.check_balance()
