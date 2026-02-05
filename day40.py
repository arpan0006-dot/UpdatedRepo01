#PRACTICE FILE-31-12-2025 -ARPAN SHANDILYA

from abc import ABC, abstractmethod



def bankdec(f):
    def w(*a,**k):
        print(f"Method Called :{f.__name__}")
        return f(*a,**k)
    return w

class Master(ABC):
    @abstractmethod
    def dep(self): pass
    @abstractmethod
    def wd(self): pass

class Bank:
    acc_list = []
    @staticmethod
    def menu():
        print("1.Savings 2.Current 3.Deposit 4.Withdraw 5.Balance 6.Accounts 7.Exit")

class Acc(Bank):

    def __init__(self, a_no, nm):
        self.__a_no = a_no
        self._nm = nm
        self.__bal = 0
        self.typ = ""

    @property
    def a_no(self):
        return self.__a_no

    @a_no.setter
    def a_no(self, value):
        if value < 0:
            print("Account number cannot be negative")
            return
        self.__a_no = value

    @property
    def nm(self):
        return self._nm

    @nm.setter
    def nm(self, value):
        if value.strip() == "":
            print("Name cannot be empty")
            return
        self._nm = value

    @property
    def bal(self):
        return self.__bal

    @bal.setter
    def bal(self, value):
        if value < 0:
            print("Balance cannot be negative")
            return
        self.__bal = value

    @bankdec
    def add(self, a_no, nm, bal, typ):
        Bank.acc_list.append([a_no, nm, bal, typ])
        print(f"Acc of {nm} opened")

class Sav(Master, Acc):
    @staticmethod
    def greet():
        print("Savings Account")
    def dep(self, a_no, amt):
        Sav.greet()
        for a in Bank.acc_list:
            if a[0] == a_no:
                a[2] += amt
                print(f"Dep {amt}")
    def wd(self, a_no, amt):
        for a in Bank.acc_list:
            if a[0] == a_no and a[2] >= amt:
                a[2] -= amt
                print(f"Wd {amt}")
    @classmethod
    def int(cls, amt):
        i = amt * 0.04
        print(f"Interest: {i}")
        return i

class Cur(Master, Acc):
    def dep(self, a_no, amt):
        for a in Bank.acc_list:
            if a[0] == a_no:
                a[2] += amt
                print(f"Deposited ₹ {amt}")

    def wd(self, a_no,amt):
        for a in Bank.acc_list:
            if a[0] == a_no:
                if a[2] + 50000 >= amt:
                    a[2] -= amt
                    print(f"Withdrwan Succesfully: ₹ {amt}")
    @classmethod
    def loan(cls, amt):
        l = amt * 5
        print(f"Loan eligible: {l}")
        return l

class BankSys:
    def __init__(self):
        self.ac = Acc(0, "")
        self.sv = Sav(0, "")
        self.cr = Cur(0, "")

    @bankdec
    def run(self):
        while True:

            Bank.menu()

            c = input("Please Input Choice: ")

            if c == '1':
                a_no = int(input("Acc No: "))
                nm = input("Name: ")
                bal = float(input("Balance: "))
                self.ac.add(a_no, nm, bal, "Savings")

            elif c == '2':
                try:
                    a_no = int(input("Acc No: "))
                    nm = input("Name: ")
                    bal = float(input("Balance: "))

                    if a_no<0:
                        raise ValueError("Account Number cannot be negative")
                    if nm.isalpha():
                        raise ValueError("Name can Only contain Alphabets A-Z")
                    if bal<0:
                        raise ValueError("Balance cannot be Negative")
                    self.ac.add(a_no, nm, bal, "Current")
                except ValueError as a:
                    print("Error :",a)


            elif c == '3':
                try:
                   a_no = int(input("Acc No: "))
                   amt = float(input("Amount: "))
                   typ = input("Type(Savings S/Current C): ")

                   if a_no<0:
                       raise ValueError("Account Number cannot be negative")
                   if amt<0:
                       raise ValueError("Amount cannot be negative")
                   if typ not in["S","C"]:
                       raise ValueError("Account Type must be S or C")
                except ValueError as e:
                    print("Value Error",e)
                if typ == 'S':
                    self.sv.dep(a_no, amt)
                else:
                    self.cr.dep(a_no, amt)

            elif c == '4':
                try:
                    a_no = int(input("Acc No: "))
                    amt = float(input("Amount: "))
                    typ = input("Type(Savings S/Current C): ")

                    if a_no<0:
                        raise ValueError("Account Number cannot be negative")
                    if amt<0:
                        raise ValueError("Amount cannot be negative")
                    if typ not in ["S","C"]:
                        raise ValueError("Account Type must be S or C")
                except ValueError as e:
                    print("Value Error:",e)
                if typ == 'S':
                    self.sv.wd(a_no, amt)
                else:
                    self.cr.wd(a_no, amt)

            elif c == '5':
                try:
                   a_no = int(input("Acc No: "))
                   if a_no<0:
                       raise  ValueError("Account Number cannot be negative")
                except ValueError as e:
                    print("Value Error:",e)
                for a in Bank.acc_list:
                    if a[0] == a_no:
                        print(f"Bal: {a[2]}")

            elif c == ('6'):
                 for i in Bank.acc_list:
                     print(i)

            elif c == '7':
                print("Exit")
                break


b=BankSys()
b.run()



