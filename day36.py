#PRACTICE FILE -26-12-2025 -ARPAN SHANDILYA

# HOSPITAL MANAGEMENT
#
'''
from abc import ABC, abstractmethod

def log_dec(f):
    def w(*a,**k):
        print(f"Function Called :{f.__name__}")
        return f(*a,**k)
    return w

class Master(ABC):

    @abstractmethod
    def adm(self):
        pass

    @abstractmethod
    def dis(self):
        pass

class Hosp:
    p_list = []
    d_list = []
    @staticmethod
    def menu():
        print("1.Add Dr 2.Add Patient 3.Admit 4.Discharge 5.Bill 6.Show Doctors 7.Show Patients 8.Exit")

class Doc(Hosp):
    def __init__(self, d_id, nm):
        self.__d_id = d_id
        self._nm = nm
        self.spec = ""

    @property
    def d_id(self):
        return self.__d_id

    @d_id.setter
    def d_id(self, value):
        if value < 0:
            print("Doctor ID cannot be negative")
            return
        self.__d_id = value

    @property
    def nm(self):
        return self._nm

    @nm.setter
    def nm(self, value):
        if value.strip() == "":
            print("Doctor name cannot be empty")
            return
        self._nm = value

    @log_dec
    def add(self, d_id, nm, sp):
        Hosp.d_list.append([d_id, nm, sp])
        print(f"Dr {nm} added")

    def show_doc(self):
        print("Doctor Details:")
        for i in Hosp.d_list:
            print(f"ID :{i[0]} ,Name :{i[1]} ,Specialization :{i[2]}")

class Pat(Hosp):
    def __init__(self, p_id, nm):
        self.__p_id = p_id
        self._nm = nm
        self.__age = 0
        self.dis = ""

    @property
    def p_id(self):
        return self.__p_id

    @p_id.setter
    def p_id(self, value):
        if value < 0:
            print("Patient ID cannot be negative")
            return
        self.__p_id = value

    @property
    def nm(self):
        return self._nm

    @nm.setter
    def nm(self, value):
        if value.strip() == "":
            print("Patient name cannot be empty")
            return
        self._nm = value

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, value):
        if value < 0 or value > 150:
            print("Age must be between 0 and 150")
            return
        self.__age = value

    @log_dec
    def add(self, p_id, nm, ag, dis):
        Hosp.p_list.append([p_id, nm, ag, dis, False])
        print(f"Patient {nm} added")

    def show_pat(self):
        print("Patient Details:")
        for i in Hosp.d_list:
            print(i)


class IPat(Master, Pat, Doc):
    @staticmethod
    def greet():
        print("In Patient Managemnt")

    def adm(self, p_id, rm):
        IPat.greet()
        for p in Hosp.p_list:
            if p[0] == p_id:
                p[4] = True
                p.append(rm)
                print(f"Admitted to room {rm}")
                return

    def dis(self, p_id):
        for p in Hosp.p_list:
            if p[0] == p_id and p[4]:
                p[4] = False
                print(f"Discharged patient {p_id}")
                return

    def bill(self, p_id):
        for p in Hosp.p_list:
            if p[0] == p_id:
                print(f"Bill: 5000 for {p[1]}")

class OPat(Master, Pat):

    def adm(self):
        print("Out Patient registered")

    def dis(self):
        print("Out Patient consultation done")

    def bill(self, p_id):
        for p in Hosp.p_list:
            if p[0] == p_id:
                print(f"Bill: 500 for {p[1]}")

class HospSys:

    def __init__(self):
        self.dc = Doc(0, "")
        self.pt = Pat(0, "")
        self.ip= IPat(0, "")
        self.op =OPat(0, "")

    @log_dec
    def run(self):
        while True:
            Hosp.menu()
            c = input("Choice: ")
            if c == '1':
                d_id = int(input("Dr ID: "))
                nm = input("Name: ")
                sp = input("Spec: ")
                self.dc.add(d_id, nm, sp)
            elif c == '2':
                p_id = int(input("Patient ID: "))
                nm = input("Name: ")
                ag = int(input("Age: "))
                dis = input("Dis: ")
                self.pt.add(p_id, nm, ag, dis)
            elif c == '3':
                p_id = int(input("Patient ID: "))
                rm = int(input("Room: "))
                self.ip.adm(p_id, rm)
            elif c == '4':
                p_id = int(input("Patient ID: "))
                self.ip.dis(p_id)
            elif c == '5':
                p_id = int(input("Patient ID: "))
                typ = input("Type(I/O): ").lower()
                if typ == 'i':
                    self.ip.bill(p_id)
                else:
                    self.op.bill(p_id)
            elif c=='6':
                self.dc.show_doc()

            elif c=='7':
                self.pt.show_pat()
            elif c == '8':
                print("Thank You")
                break


h=HospSys()
h.run()
'''
# ---------------------------------------
# Bank manangement
'''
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
            c = input("Choice: ")
            if c == '1':
                a_no = int(input("Acc No: "))
                nm = input("Name: ")
                bal = float(input("Balance: "))
                self.ac.add(a_no, nm, bal, "Savings")
            elif c == '2':
                a_no = int(input("Acc No: "))
                nm = input("Name: ")
                bal = float(input("Balance: "))
                self.ac.add(a_no, nm, bal, "Current")
            elif c == '3':
                a_no = int(input("Acc No: "))
                amt = float(input("Amount: "))
                typ = input("Type(Savings S/Current C): ")
                if typ == 'S':
                    self.sv.dep(a_no, amt)
                else:
                    self.cr.dep(a_no, amt)

            elif c == '4':
                a_no = int(input("Acc No: "))
                amt = float(input("Amount: "))
                typ = input("Type(Savings S/Current C): ").lower()
                if typ == 's':
                    self.sv.wd(a_no, amt)
                else:
                    self.cr.wd(a_no, amt)

            elif c == '5':
                a_no = int(input("Acc No: "))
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
'''
# ----------------------------------
#
# Cloth/Ecommerce Managemnt
#
'''
from abc import ABC, abstractmethod

def clothdec(f):
    def w(*a,**k):
        print(f"Method Called : {f.__name__}")
        return f(*a,**k)
    return w

class Master(ABC):
    @abstractmethod
    def sell(self):
        pass
    @abstractmethod
    def price(self):
        pass

class Brand:
    inv = []
    cust_list = []
    @staticmethod
    def menu():
        print("1.Add Item 2.Reg Cust 3.Sell(Regular) 4.Sell(Premium) 5.Price 6.Upgrade 7.Show Invoices 8.Customers 9.Exit")

class Item(Brand):

    def __init__(self, i_id, nm):
        self.__i_id = i_id
        self._nm = nm
        self.__pr = 0
        self.__sz = ""

    @property
    def i_id(self):
        return self.__i_id  #Returning Private Variable

    @i_id.setter
    def i_id(self, value):
        if value < 0:
            print("Item ID cannot be negative")
            return
        self.__i_id = value   #Setting private variable

    @property
    def nm(self):
        return self._nm

    @nm.setter
    def nm(self, value):
        if value.strip() == "":
            print("Item name cannot be empty")
            return
        self._nm = value

    @property
    def pr(self):
        return self.__pr

    @pr.setter
    def pr(self, value):
        if value < 0:
            print("Price cannot be negative")
            return
        self.__pr = value

    @property
    def sz(self):
        return self.__sz

    @sz.setter
    def sz(self, value):
        if value.strip() == "":
            print("Size cannot be empty")
            return
        self.__sz = value

    @clothdec
    def add(self, i_id, nm, pr, sz):
        Brand.inv.append([i_id, nm, pr, sz, 0])
        print(f"Item {nm} added")
        
    def show_items(self):
        for i in Brand.inv:
            print(i)
        

class Cust(Brand):

    def __init__(self, c_id, nm):
        self.__c_id = c_id
        self._nm = nm
        self.typ = "Reg"

    @property
    def c_id(self):
        return self.__c_id

    @c_id.setter
    def c_id(self, value):
        if value < 0:
            print("Customer ID cannot be negative")
            return
        self.__c_id = value

    @property
    def nm(self):
        return self._nm

    @nm.setter
    def nm(self, value):
        if value.strip() == "":
            print("Customer name cannot be empty")
            return
        self._nm = value

    @clothdec
    def reg(self, c_id, nm):
        Brand.cust_list.append([c_id, nm, "Reg"])
        print(f"Cust {nm} registered")

class Reg(Master, Item, Cust):
    @staticmethod
    def greet():
        print("Regular")

    def sell(self, c_id, i_id):
        Reg.greet()
        for it in Brand.inv:
            if it[0] == i_id:
                it[4] += 1
                print(f"Sold: {it[1]}")

    def price(self, i_id):
        for it in Brand.inv:
            if it[0] == i_id:
                print(f"Price: {it[2]}")



class Prem(Master, Item, Cust):
    def sell(self, c_id, i_id):
        print("Premium: 15% off")
        for it in Brand.inv:
            if it[0] == i_id:
                it[4] += 1
                print(f"Sold: {it[1]}")
    def price(self, i_id):
        for it in Brand.inv:
            if it[0] == i_id:
                pr = it[2] * 0.85
                print(f"Price: {pr}")
    @classmethod
    def upg(cls, c_id):
        for c in Brand.cust_list:
            if c[0] == c_id:
                c[2] = "Prem"
                print("Upgraded to Premium")

class BrandSys:
    def __init__(self):
        self.it = Item(0, "")
        self.cs = Cust(0, "")
        self.rg = Reg(0, "")
        self.pm = Prem(0, "")


    @clothdec
    def run(self):
        while True:
            Brand.menu()
            c = input(" Input Your Choice: ")
            if c == '1':
                i_id = int(input("Item ID: "))
                nm = input("Name: ")
                pr = float(input("Price: "))
                sz = input("Size: ")
                self.it.add(i_id, nm, pr, sz)
            elif c == '2':
                c_id = int(input("Cust ID: "))
                nm = input("Name: ")
                self.cs.reg(c_id, nm)
            elif c == '3':
                c_id = int(input("Cust ID: "))
                i_id = int(input("Item ID: "))
                self.rg.sell(c_id, i_id)
            elif c == '4':
                c_id = int(input("Cust ID: "))
                i_id = int(input("Item ID: "))
                self.pm.sell(c_id, i_id)
            elif c == '5':
                i_id = int(input("Item ID: "))
                is_prem = False
                for c in Brand.cust_list:
                    is_prem = c[2] == "Prem"
                if is_prem:
                    self.pm.price(i_id)
                else:
                    self.rg.price(i_id)

            elif c == '6':
                c_id = int(input("Cust ID: "))
                Prem.upg(c_id)

            elif c == '7':
                print("Invoices:")
                for x in Brand.inv:
                    print(x)

            elif c == '8':
                print("Customers:")
                for i in Brand.cust_list:
                    print(i)

            elif c == '9':
                print("Thanks for USing")
                break

b=BrandSys()
b.run()
'''
# -----------------------------------------------------------

# FOOD Order

from abc import ABC, abstractmethod


def fooddeco(f):
    def w(*a,**k):
        print(f"Method Called :{f.__name__}")
        return f(*a,**k)
    return w

class Master(ABC):
    @abstractmethod
    def ord(self): pass
    @abstractmethod
    def bill(self): pass

class Rest:
    menu=[]
    ord_list =[]
    @staticmethod
    def show_menu():
        print("1.Add Item 2.Order(Dine-IN) 3.Order(Delivery) 4.Bill 5.Show all Items 6.Exit")

class Item(Rest):

    def __init__(self, i_id, nm):
        self.__i_id = i_id
        self._nm = nm
        self.__pr = 0

    @property
    def i_id(self):
        return self.__i_id

    @i_id.setter
    def i_id(self, value):
        if value < 0:
            print("Item ID cannot be negative")
            return
        self.__i_id = value

    @property
    def nm(self):
        return self._nm

    @nm.setter
    def nm(self, value):
        if value.strip() == "":
            print("Item name cannot be empty")
            return
        self._nm = value

    @property
    def pr(self):
        return self.__pr

    @pr.setter
    def pr(self, value):
        if value < 0:
            print("Price cannot be negative")
            return
        self.__pr = value

    @fooddeco
    def add(self, i_id, nm, pr):
        Rest.menu.append([i_id, nm, pr])
        print(f"Item {nm} added")

class Din(Master, Item):
    @staticmethod
    def greet():
        print("Welcome to Dine-IN")

    def ord(self, o_id, tb, it):
        Din.greet()
        Rest.ord_list.append([o_id, tb, it, "Din", 0])
        print(f"Order {o_id} placed")

    def bill(self, o_id):
        for o in Rest.ord_list:
            if o[0] == o_id:
                tot = 0
                for it in o[2]:
                    tot += it[2]
                gst = tot * 0.05
                o[4] = tot + gst
                print(f"Bill: {o[4]}")

class Del(Master,Item):

    def ord(self, o_id, ad, it):
        Rest.ord_list.append([o_id, ad, it, "Del", 0])
        print(f"Delivery order {o_id} placed")

    def bill(self, o_id):
        for o in Rest.ord_list:
            if o[0] == o_id:
                tot = 0
                for it in o[2]:
                    tot += it[2]
                dlv = 50
                o[4] = tot + dlv
                print(f"Bill: {o[4]} with delivery")

    @classmethod
    def coup(cls, bill, code):
        if code == "SAVE10":
            dis = bill * 0.1
            print(f"Discount: {dis}")

class RestSys:
    def __init__(self):
        self.it = Item(0, "")
        self.d = Din(0, "")
        self.dl = Del(0, "")


    @fooddeco
    def run(self):
        while True:
            Rest.show_menu()
            print()
            c = input("Enter your choice>: ")

            if c == '1':
                i_id = int(input("Item ID: "))
                nm = input("Name: ")
                pr = float(input("Price: "))
                self.it.add(i_id, nm, pr)

            elif c == '2':
                o_id = int(input("Order ID: "))
                tb = int(input("Table: "))
                it = [[1, "Pizza", 300], [2, "Coke", 50]]
                self.d.ord(o_id, tb, it)

            elif c == '3':
                o_id = int(input("Order ID: "))
                ad = input("Address: ")
                it = [[1, "Pizza", 300], [2, "Coke", 50]]
                self.dl.ord(o_id, ad, it)

            elif c == '4':
                o_id = int(input("Order ID: "))
                inp=input("Type(DINING D /Delivery L): ").lower()
                if inp == 'd':
                    self.d.bill(o_id)
                else:
                    self.dl.bill(o_id)

            elif c == '5':
                 for i in Rest.menu:
                     print(i)

            elif c == '6':
                print("Exit")
                break

r=RestSys()
r.run()
'''
# -----------------------------------------
# Travel System Management

from abc import ABC, abstractmethod

def tdec(f):
    def w(*a,**k):
        print(f"Method Called :{f.__name__}")
        return f(*a,**k)
    return w

class Master(ABC):
    @abstractmethod
    def booking(self): pass
    @abstractmethod
    def cancel(self): pass

class Travel:
    pkg_list = []
    booking_list = []
    @staticmethod
    def menu():
        print("1.Add Pkg 2.Book(Domes) 3.Book(Intl) 4.Cancel 5.Price 6.Exit")

class Pkg(Travel):
    def __init__(self, p_id, nm):
        self.__p_id = p_id
        self._nm = nm
        self.__pr = 0

    @property
    def p_id(self):
        return self.__p_id

    @p_id.setter
    def p_id(self, value):
        if value < 0:
            print("Package ID cannot be negative")
            return
        self.__p_id = value

    @property
    def nm(self):
        return self._nm

    @nm.setter
    def nm(self, value):
        if value.strip() == "":
            print("Package name cannot be empty")
            return
        self._nm = value

    @property
    def pr(self):
        return self.__pr

    @pr.setter
    def pr(self, value):
        if value < 0:
            print("Price cannot be negative")
            return
        self.__pr = value

    @tdec
    def add(self, p_id, nm, pr, days):
        Travel.pkg_list.append([p_id, nm, pr, days])
        print(f"Package {nm} added")

class Domes(Master, Pkg):
    @staticmethod
    def greet(): print("domestic")
    def booking(self, b_id, p_id, nm):
        Domes.greet()
        for p in Travel.pkg_list:
            if p[0] == p_id:
                Travel.booking_list.append([b_id, nm, p_id, "Domestic", 0])
                print(f"Booked: {nm}")

    def cancel(self, b_id):
        for b in Travel.booking_list:
            if b[0] == b_id:
                Travel.booking_list.remove(b)
                print(f"Cancelled booking {b_id}")

    def price(self, p_id):
        for p in Travel.pkg_list:
            if p[0] == p_id:
                print(f"Price: ₹{p[2]}")

class Intl(Master,Pkg):


    def booking(self, b_id, p_id, nm):
        print("International: Passport required")
        for p in Travel.pkg_list:
            if p[0] == p_id:
                Travel.booking_list.append([b_id, nm, p_id, "Intl", 0])
                print(f"Booked: {nm}")

    def cancel(self, b_id):
        for b in Travel.booking_list:
            if b[0] == b_id:
                Travel.booking_list.remove(b)
                print(f"Cancelled: {b_id}")

    def price(self, p_id):
        for p in Travel.pkg_list:
            if p[0]==p_id:
                extra = p[2]*0.2
                print(f"Price: ₹{p[2] + extra} (20% extra)")

    @classmethod
    def visa(cls, c):
        print(f"Visa required for {c}")

class TravelSys:

    def __init__(self):
        self.pkg = Pkg(0, "")
        self.dom=Domes(0, "")
        self.intl = Intl(0, "")

    @tdec
    def run(self):
        while True:
            Travel.menu()
            c = input("Please Enter Choice: ")

            if c == '1':
                p_id = int(input("Pkg ID: "))
                nm = input("Name: ")
                pr = float(input("Price: "))
                dy = int(input("Days: "))
                self.pkg.add(p_id, nm, pr, dy)



            elif c == '2':
                b_id = int(input("Book ID: "))
                p_id = int(input("Pkg ID: "))
                nm = input("Name: ")
                self.dom.booking(b_id, p_id, nm)

            elif c == '3':
                b_id = int(input("Book ID: "))
                p_id = int(input("Pkg ID: "))
                nm = input("Name: ")
                self.intl.booking(b_id, p_id, nm)

            elif c == '4':
                b_id = int(input("Book ID: "))
                typ = input("Type(D/I): ")
                if typ == 'D':
                    self.dom.cancel(b_id)
                else:
                    self.intl.cancel(b_id)


            elif c == '5':
                p_id = int(input("Package ID: "))
                typ = input("Type(D/I): ")
                if typ == 'D':
                    self.dom.price(p_id)
                else:
                    self.intl.price(p_id)

            elif c == '6':
                print("Exit")
                break


t=TravelSys()
t.run()
'''