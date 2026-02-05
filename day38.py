#PRACTICE FILE -29-12-2025 -ARPAN SHANDILYA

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
    menu=[["001","Pizza",250],["002","Garlic Bread",115],["003","Garlic Knots",150],["004","Coke",50]]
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
                it = Rest.menu[n]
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
                if len(Rest.menu) == 0:
                    print("Menu empty")
                else:
                   for i in Rest.menu:
                      print(i)

            elif c == '6':
                print("Exit")
                break

r=RestSys()
r.run()

#_________________________________________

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
        print("1.Add Dr \n 2.Add Patient \n 3.Admit \n 4.Discharge \n5.Bill \n6.Show Doctors \n7.Show Patients \n8.Exit")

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
                print(f"Bill: 1000 for :{p[1]}")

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
            c = input("Enter your Choice: ")

            if c == '1':
                d_id = int(input("Dr ID: "))
                nm = input("Name: ")
                sp = input("Spec: ")
                self.dc.add(d_id, nm, sp)

            elif c == '2':
                p_id = int(input("Patient ID: "))
                nm = input("Name: ")
                ag = int(input("Age: "))
                dis= True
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
                print("Thank You For Using Hospital")
                break


h=HospSys()
h.run()