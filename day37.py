#PRACTICE FILE -27-12-2025 -ARPAN SHANDILYA

#SCHOOL MANAGEMENT SYSTEM
'''
from abc import ABC, abstractmethod

def school(f):       #Decorator
    def w(*a,**k):
        print(f"Method Called :{f.__name__}")
        return f(*a,**k)
    return w

class Master(ABC):   #Abstraction
    @abstractmethod
    def enr(self): pass
    @abstractmethod
    def mks(self): pass

class School:
    std_list=[]
    mrk_list=[]
    @staticmethod
    def menu():
        print("1.Enroll(UG) 2.Enroll(PG) 3.Marks 4.Grade 5.Report 6.Exit 7.Marks List 8.Student List")

class Std(School):
    def __init__(self,s_id,nm):
        self.__s_id = s_id
        self._nm =nm
        self.__gpa= 0

    @property
    def s_id(self):
        return self.__s_id

    @s_id.setter            #Using Variablename.setter
    def s_id(self, value):
        if value < 0:
            print("Student ID cannot be negative")
            return
        self.__s_id = value

    @property
    def nm(self):
        return self._nm

    @nm.setter
    def nm(self, value):
        if value.strip()=="":
            print("Name cannot be empty")
            return
        self._nm = value

    @property
    def gpa(self):
        return self.__gpa

    @gpa.setter
    def gpa(self, value):
        if value < 0 or value > 4:
            print("GPA must be between 0 and 4")
            return
        self.__gpa = value

    @school
    def add(self, s_id, nm, yr):
        School.std_list.append([s_id, nm, yr, []])
        print(f"Student {nm} added")

class UG(Master, Std):

    @staticmethod
    def greet():
        print("Under Graduate Class")

    def enr(self,s_id, nm, yr):
        UG.greet()
        School.std_list.append([s_id, nm, yr, "UG"])
        print(f"UG enrolled: {nm}")

    def mks(self, s_id, m1, m2, m3):
        for s in School.std_list:
            if s[0] == s_id:
                tot = m1 + m2 + m3
                avg = tot / 3
                School.mrk_list.append([s_id, m1, m2, m3, avg])
                print(f"Marks saved: {avg}")

    def grade(self, s_id):
        for m in School.mrk_list:
            if m[0] == s_id:
                if m[4] >= 80:
                    print("Grade:A")
                elif m[4] >= 70:
                    print("Grade: B")
                elif m[4] >= 60:
                    print("Grade: C")
                elif m[4] >= 50:
                    print("Grade: D")
                else:
                    print("Grade: Fail")

class PG(Master, Std):

    def enr(self, s_id, nm, yr):
        print("Welcome to Post Gradute")
        School.std_list.append([s_id, nm, yr, "PG"])
        print(f"PG enrolled: {nm}")

    def mks(self, s_id, m1, m2, m3, m4):
        for s in School.std_list:
            if s[0] == s_id:
                tot = m1 + m2 + m3 + m4
                avg = tot/4
                School.mrk_list.append([s_id, m1, m2, m3, m4, avg])
                print(f"Marks saved: {avg}")

    def grade(self, s_id):
        for m in School.mrk_list:
            if m[0] == s_id:
                if m[-1] >= 90:
                    print("Grade: A+")
                elif m[-1] >= 80:
                    print("Grade: A")
                elif m[-1] >= 70:
                    print("Grade: B+")
                elif m[-1] >= 60:
                    print("Grade: B+")
                else:
                    print("Grade: C")

    @classmethod
    def scholar(cls, s_id):
        for m in School.mrk_list:
            if m[0] == s_id and m[-1] >= 90:
                print("You Received Scholarship of: ₹50000")

class SchoolSys:
    def __init__(self):
        self.std = Std(0, "")
        self.ug = UG(0, "")
        self.pg = PG(0, "")

    @school
    def run(self):
        while True:
            School.menu()
            c = input("INPUT Choice: ")

            if c == '1':
                s_id = int(input("Std ID: "))
                nm = input("Name: ")
                yr = int(input("Year: "))
                self.ug.enr(s_id, nm, yr)

            elif c == '2':
                s_id = int(input("Std ID: "))
                nm = input("Name: ")
                yr = int(input("Year: "))
                self.pg.enr(s_id, nm, yr)

            elif c == '3':
                s_id = int(input("Std ID: "))
                id=input("Type(U/P): ")
                if id== 'U':
                    m1 = float(input("M1: "))
                    m2 = float(input("M2: "))
                    m3 = float(input("M3: "))
                    self.ug.mks(s_id, m1, m2, m3)
                elif id=='P':
                    m1 = float(input("M1: "))
                    m2 = float(input("M2: "))
                    m3 = float(input("M3: "))
                    m4 = float(input("M4: "))
                    self.pg.mks(s_id, m1, m2, m3, m4)


            elif c == '4':
                s_id = int(input("Std ID: "))
                typ = input("Type(U/P): ")
                if id=='U':
                    self.ug.grade(s_id)
                else:
                    self.pg.grade(s_id)


            elif c == '5':
                s_id = int(input("Std ID: "))
                PG.scholar(s_id)


            elif c == '6':
                print("System Exit Selected")
                break

            elif c =='7':
                print("Marks List ")
                for i in School.mrk_list:
                    print(i)

            elif c=='8':
                print("Student List")
                for i in School.std_list:
                    print(i)


s=SchoolSys()
s.run()


# -------------------------------------------
#
# vehicle rental system
#
# from abc import ABC, abstractmethod
#
#
# def vehicle(f):
#     def w(*a, **k):
#         print(f"Function Called :{f.__name__}")
#         return f(*a, **k)
#
#     return w
#
#
# class Master(ABC):
#
#     @abstractmethod
#     def rent(self):
#         pass
#
#     @abstractmethod
#     def ret(self):
#         pass
#
#
# class Rental:
#     veh_list = []
#     rent_list = []
#
#     @staticmethod
#     def menu():
#         print("1.Add Vehicle(Car) 2.Add Vehicle(Bike) 3.Rent 4.Return 5.Bill 6.Exit")
#
#
# class Veh(Rental):
#
#     def __init__(self, v_id, nm):
#         self.__v_id = v_id
#         self._nm = nm
#         self.__pr = 0
#
#     @property
#     def v_id(self):
#         return self.__v_id
#
#     @v_id.setter
#     def v_id(self, value):
#         if value < 0:
#             print("Vehicle ID cannot be negative")
#             return
#         self.__v_id = value
#
#     @property
#     def nm(self):
#         return self._nm
#
#     @nm.setter
#     def nm(self, value):
#         if value.strip() == "":
#             print("Vehicle name cannot be empty")
#             return
#         self._nm = value
#
#     @property
#     def pr(self):
#         return self.__pr
#
#     @pr.setter
#     def pr(self, value):
#         if value < 0:
#             print("Price cannot be negative")
#             return
#         self.__pr = value
#
#     @vehicle
#     def add(self, v_id, nm, pr, typ):
#         Rental.veh_list.append([v_id, nm, pr, typ, True])
#         print(f"Vehicle {nm} added")
#
#
# class Car(Master, Veh):
#
#     @staticmethod
#     def greet():
#         print("Car Rental System")
#
#     def rent(self, r_id, v_id, nm, dy):
#         Car.greet()
#         for v in Rental.veh_list:
#             if v[0] == v_id and v[4]:
#                 v[4] = False
#                 Rental.rent_list.append([r_id, nm, v_id, dy, "Car", 0])
#                 print(f"Car :{v_id} rented to :{nm}")
#
#     def ret(self, r_id):
#         for r in Rental.rent_list:
#             if r[0] == r_id:
#                 for v in Rental.veh_list:
#                     if v[0] == r[2]:
#                         v[4] = True
#                 print(f"Car returned")
#
#     def bill(self, r_id):
#         for r in Rental.rent_list:
#             if r[0] == r_id:
#                 for v in Rental.veh_list:
#                     if v[0] == r[2]:
#                         tot = v[2] * r[3]
#                         ins = tot * 0.1
#                         print(f"Bill: {tot + ins} (10% insurance)")
#
#
# class Bike(Master, Veh):
#
#     def rent(self, r_id, v_id, nm, dy):
#         print("Helmet required")
#         for v in Rental.veh_list:
#             if v[0] == v_id and v[4]:
#                 v[4] = False
#                 Rental.rent_list.append([r_id, nm, v_id, dy, "Bike", 0])
#                 print(f"Bike :{v_id} rented to : {nm}")
#
#     def ret(self, r_id):
#         for r in Rental.rent_list:
#             if r[0] == r_id:
#                 for v in Rental.veh_list:
#                     if v[0] == r[2]:
#                         v[4] = True
#                 print(f"Bike returned")
#
#     def bill(self, r_id):
#         for r in Rental.rent_list:
#             if r[0] == r_id:
#                 for v in Rental.veh_list:
#                     if v[0] == r[2]:
#                         tot = v[2] * r[3]
#                         print(f"Bill: {tot}")
#
#     @classmethod
#     def dmg(cls, r_id, amt):
#         print(f"Damage charge: ₹{amt}")
#
#
# class RentalSys:
#     def __init__(self):
#         self.veh = Veh(0, "")
#         self.car = Car(0, "")
#         self.bike = Bike(0, "")
#
#     @vehicle
#     def run(self):
#         while True:
#             Rental.menu()
#             c = input("Please select Choice from Menu: ")
#
#             if c == '1':
#                 v_id = int(input("Vehicle ID: "))
#                 nm = input("Name: ")
#                 pr = float(input("Price per day: "))
#                 self.veh.add(v_id, nm, pr, "Car")
#
#             elif c == '2':
#                 v_id = int(input("Veh ID: "))
#                 nm = input("Name: ")
#                 pr = float(input("Price/day: "))
#                 self.veh.add(v_id, nm, pr, "Bike")
#
#             elif c == '3':
#                 r_id = int(input("Rent ID: "))
#                 v_id = int(input("Veh ID: "))
#                 nm = input("Name: ")
#                 dy = int(input("Days: "))
#                 imp = input("Type(C/B): ").lower()
#                 if imp == 'c':
#                     self.car.rent(r_id, v_id, nm, dy)
#                 else:
#                     self.bike.rent(r_id, v_id, nm, dy)
#
#             elif c == '4':
#                 r_id = int(input("Rent ID: "))
#                 typ = input("Type(C/B): ")
#                 if typ == 'C':
#                     self.car.ret(r_id)
#                 else:
#                     self.bike.ret(r_id)
#
#             elif c == '5':
#                 r_id = int(input("Rent ID: "))
#                 typ = input("Type(C/B): ")
#                 if typ == 'C':
#                     self.car.bill(r_id)
#                 else:
#                     self.bike.bill(r_id)
#
#             elif c == '6':
#                 print("Exiting Now Thanks For Using ")
#                 break
#
#
# rn = RentalSys()
# rn.run()

# ========------------------------------------

#Ecommerce

# from abc import ABC, abstractmethod
#
#
# def ecom_dec(f):
#     def w(*a, **k):
#         print(f"Function Called :{f.__name__}")
#         return f(*a, **k)
#
#     return w
#
#
# class Master(ABC):
#     @abstractmethod
#     def buy(self): pass
#
#     @abstractmethod
#     def bill(self): pass
#
#
# class EcommerceSite:
#     prod_list = [["P001", "Laptop", 50000], ["P002", "Phone", 20000], ["P003", "Headphones", 2000],
#                  ["P004", "Mouse", 500]]
#     cart_list = []
#
#     @staticmethod
#     def menu():
#         print("1.Show Products 2.Add to Cart 3.View Cart 4.Bill 5.Exit")
#
#
# class Prod(EcommerceSite):
#     def __init__(self, p_id, nm):
#         self.__p_id = p_id
#         self._nm = nm
#         self.__pr = 0
#
#     @property
#     def p_id(self):
#         return self.__p_id
#
#     @p_id.setter
#     def p_id(self, value):
#         if value < 0:
#             print("Product ID cannot be negative")
#             return
#         self.__p_id = value
#
#     @property
#     def nm(self):
#         return self._nm
#
#     @nm.setter
#     def nm(self, value):
#         if value.strip() == "":
#             print("Product name cannot be empty")
#             return
#         self._nm = value
#
#     @property
#     def pr(self):
#         return self.__pr
#
#     @pr.setter
#     def pr(self, value):
#         if value < 0:
#             print("Price cannot be negative")
#             return
#         self.__pr = value
#
#     def show_prod(self):
#         print("\nAvailable Products:")
#         for i in EcommerceSite.prod_list:
#             print(f"ID: {i[0]} | Name: {i[1]} | Price: ₹{i[2]}")
#         print()
#
#
# class Customer(Master, Prod):
#     def __init__(self, c_id, nm):
#         self.__c_id = c_id
#         self._nm = nm
#         self.total = 0
#
#     @property
#     def c_id(self):
#         return self.__c_id
#
#     @c_id.setter
#     def c_id(self,value):
#         if value < 0:
#             print("Customer ID cannot be negative")
#             return
#         self.__c_id =value
#
#     @property
#     def nm(self):
#         return self._nm
#
#     @nm.setter
#     def nm(self, value):
#         if value.strip()=="":
#             print("Customer name cannot be empty")
#             return
#         self._nm=value
#
#     @ecom_dec
#     def buy(self, p_id, qty):
#         for p in EcommerceSite.prod_list:
#             if p[0] == p_id:
#                 cost = p[2] * qty
#                 EcommerceSite.cart_list.append([p[0], p[1], qty, p[2], cost])
#                 print(f"Added {qty} x {p[1]} to cart")
#                 return
#         print("Product not found")
#
#     @ecom_dec
#     def bill(self):
#         EcommerceSite.cart_list = []
#         if len(EcommerceSite.cart_list) == 0:
#             print("Cart is empty!")
#             return
#
#         print(f"++++++++")
#         print(f"Bill for {self._nm}")
#         print()
#         total=0
#         for item in EcommerceSite.cart_list:
#             print(f"{item[1]} x {item[2]} = ₹{item[4]}")
#             total += item[4]
#
#         gst =total * 0.18
#         grand_total=total + gst
#         print(f"\nSubtotal: ₹{total}")
#         print(f"GST (18%): ₹{gst:.2f}")
#         print(f"Grand Total: ₹{grand_total}")
#
#
#
# class EcommerceSys:
#     def __init__(self):
#         self.prod = Prod(0, "")
#         self.cust = Customer(0, "")
#
#     @ecom_dec
#     def run(self):
#         print("Welcome to Online Store!")
#         c_id = int(input("Enter Customer ID: "))
#         nm = input("Enter Name: ")
#         self.cust = Customer(c_id, nm)
#
#         while True:
#             EcommerceSite.menu()
#             choice = input("Choice: ")
#
#             if choice == '1':
#                 self.prod.show_prod()
#
#             elif choice == '2':
#                 p_id = input("Enter Product ID: ")
#                 qty = int(input("Quantity: "))
#                 self.cust.buy(p_id, qty)
#
#             elif choice == '3':
#                 print("\nYour Cart:")
#                 for item in EcommerceSite.cart_list:
#                     print(f"{item[1]} x {item[2]} = ₹{item[4]}")
#                 print()
#
#             elif choice == '4':
#                 self.cust.bill()
#
#             elif choice == '5':
#                 print("Thank you for shopping!")
#                 break
#
#             else:
#                 print("Invalid INput")
#
#
# e = EcommerceSys()
# e.run()
# ==============================================
#
# IT Company

# from abc import ABC, abstractmethod
#
# from datetime import date
#
#
# class CompanyBase(ABC):  # Abstraction
#     @abstractmethod
#     def assign_project(self):
#         pass

    # @abstractmethod
    # def view_projects(self):
#         pass
#
#     def welcome(self):  # Concrete Method
#         pass


# class Company:
#     elist = []  # Employee list
#     plist = []  # Project list
#
#     @staticmethod
#     def display_menu():
#         print("---------------------------------------")
#         print("Welcome To TEK PYRAMID ")
#         print()
#         print("1. Add Employee")
#         print("2. Remove Employee")
#         print("3. Show All Employees")
#         print("4. Assign Project to Employee")
#         print("5. View Employee Projects")
#         print("6. Show All Projects")
#         print("7. Update Project Status")
#         print("8. Exit")
#         print()
#
#
# class Employee(Company):  # Single Inheritance
#     def __init__(self, eid, ename, dept):
#         self.__salary = 0  # Private Attribute
#         self.eid = eid
#         self._ename = ename  # Protected Attribute
#         self.dept = dept
#
#     @property
#     def salary(self):
#         """Get the employee salary"""
#         return self.__salary
#
#     @salary.setter
#     def salary(self, value):
#         if value < 0:
#             print("Salary cannot be negative")
#             return
#         self.__salary = value
#
#     @property
#     def ename(self):
#         return self._ename
#
#     @ename.setter
#     def ename(self, value):
#
#         if value.strip() == "":
#             print("Employee name cannot be empty")
#             return
#         self._ename = value
#
#     def add_employee(self, eid, ename, dept):
#         for emp in Company.elist:
#             if emp[0] == eid:
#                 print("Employee ID Already Exists")
#                 return
#             elif emp[1] == ename:
#                 print("Employee Name Already Exists")
#                 return
#
#         employee = [eid, ename, dept, []]  # Used empty list toi add projects later
#         Company.elist.append(employee)
#         print(f"Employee '{ename}' added successfully")
#
#     def remove_employee(self, eid):
#         count = 0
#         for emp in Company.elist:
#             if emp[0] == eid:
#                 Company.elist.remove(emp)
#                 count += 1
#
#         if count > 0:
#             print("Employee Successfully Removed")
#         else:
#             print("Failed to Remove Employee")
#
#     def show_employees(self):
#         if len(Company.elist) == 0:
#             print("No employees in database")
#             return
#
#         print("All Employees:")
#         print()
#         for emp in Company.elist:
#             print(f"ID: {emp[0]} | Name: {emp[1]} | Dept: {emp[2]} | Projects: {len(emp[3])}")
#         print()
#
#
# class ProjectManager(CompanyBase, Employee):  # Multiple Inheritance
#     def __init__(self, pid, pname, eid, ename, dept):
#         Employee.__init__(self, eid, ename, dept)
#         self.pid = pid
#         self.pname = pname
#         self._status = "Pending"
#         self.assigned_date = date.today()
#
#     @property
#     def status(self):
#         return self._status
#
#     @status.setter
#     def status(self, value):
#         valid_statuses = ["Pending", "In Progress", "Completed"]
#         if value not in valid_statuses:
#             print(f"Invalid Status. Use: {valid_statuses}")
#             return
#         self._status = value
#
#     @staticmethod
#     def welcome():
#         print("Welcome to Project Assignment System")
#
#     def assign_project(self, pid, pname, eid):
#         ProjectManager.welcome()
#         count = 0
#
#         for emp in Company.elist:
#             if emp[0] == eid:
#                 project = [pid, pname, eid, "Pending", self.assigned_date]
#                 emp[3].append(project)
#                 Company.plist.append(project)
#                 count += 1
#                 break
#
#         if count == 0:
#             print("Employee not found")
#         else:
#             print(f"Project '{pname}' assigned to Employee ID: {eid}")
#
#     def view_projects(self, eid):
#         found = False
#         for emp in Company.elist:
#             if emp[0] == eid:
#                 found = True
#                 if len(emp[3]) == 0:
#                     print(f"No projects assigned to {emp[1]}")
#                 else:
#                     print(f"Projects for {emp[1]}:")
#                     for proj in emp[3]:
#                         print(f"  - ID: {proj[0]} | Name: {proj[1]} | Status: {proj[3]}")
#                 break
#
#         if not found:
#             print("Employee not found")
#
#     @classmethod
#     def update_status(cls, pid, new_status):
#         updated = False
#         valid = ["Pending", "In Progress", "Completed"]
#
#         if new_status not in valid:
#             print(f"Invalid Status. Use: {valid}")
#             return
#
#         for emp in Company.elist:
#             for proj in emp[3]:
#                 if proj[0] == pid:
#                     proj[3] = new_status
#                     updated = True
#                     break
#
#         if updated:
#             print(f"Project {pid} status updated to '{new_status}'")
#         else:
#             print("Project not found")
#
#     def show_all_projects(self):
#         if len(Company.plist) == 0:
#             print("No projects assigned yet")
#             return
#
#         print("All Projects:")
#         print()
#         for proj in Company.plist:
#             print(f"ID: {proj[0]} | Name: {proj[1]} | Assigned to: {proj[2]} | Status: {proj[3]}")
#         print()
#
#
# class CompanySystem:
#     def __init__(self):
#         self.employee = Employee(0, "", "")
#         self.pm = ProjectManager(0, "", 0, "", "")
#
#     def run(self):
#         while True:
#             Company.display_menu()
#             choice = input("Enter your choice (1-8): ")
#
#             if choice == '1':
#                 eid = int(input("Enter Employee ID: "))
#                 ename = input("Enter Employee Name: ")
#                 dept = input("Enter Department: ")
#                 self.employee.add_employee(eid, ename, dept)
#
#             elif choice == '2':
#                 eid = int(input("Enter Employee ID to remove: "))
#                 self.employee.remove_employee(eid)
#
#             elif choice == '3':
#                 self.employee.show_employees()
#
#             elif choice == '4':
#                 pid = int(input("Enter Project ID: "))
#                 pname = input("Enter Project Name: ")
#                 eid = int(input("Enter Employee ID: "))
#                 self.pm.assign_project(pid, pname, eid)
#
#             elif choice == '5':
#                 eid = int(input("Enter Employee ID: "))
#                 self.pm.view_projects(eid)
#
#             elif choice == '6':
#                 self.pm.show_all_projects()
#
#             elif choice == '7':
#                 pid = int(input("Enter Project ID: "))
#                 status = input("Enter new status (Pending/In Progress/Completed): ")
#                 ProjectManager.update_status(pid, status)
#
#             elif choice == '8':
#                 print("Thank You for Using Tek Pyramid")
#                 break
#
#             else:
#                 print("Invalid choice - Please try again.")
#
#
# system = CompanySystem()
# system.run()

#_------------------------------------------------------

#Number Game

# import random
#
# from abc import ABC, abstractmethod
#
#
# class Main(ABC):  # Abstraction
#     @abstractmethod
#     def comp(self):
#         pass
#
#     @abstractmethod
#     def get_name(self):
#         pass
#
#
# class Player(Main):  # INheriting Abstract Class
#     def __init__(self, name):
#         self._name = name  # Protected attribute
#         self._score=0     # Protected attribute
#         self.__left=5      # Private attribute
#         self.__cnum=0  # Private attribute
#
#     @property
#     def score(self):
#         return self._score
#
#     @score.setter
#     def score(self, value):
#         if value < 0:
#             print("Score cannot be negative")
#             return
#         self._score=value
#
#     @property
#     def name(self):
#         return self._name
#
#     @property
#     def left(self):
#         return self.__left
#
#     def comp(self):
#         pass
#
#     def get_name(self):
#         return self._name
#
#     def add_score(self, points):
#         self._score += points
#
#     def turn(self):
#         self.__left-=1
#
#     def info(self):
#         return f"Player :{self._name} > Score: {self._score} > Turns Left: {self.__left}"
#
#     def t_zero(self):
#         return self.__left==0
#
#
# class HumanPlayer(Player):  # Single Inheritance
#     def comp(self):
#         print(f"\n{self._name} turn")
#         input("Press Enter to Generate Number")
#         random_num=random.randint(1, 10)
#         print(f"Random number generated: {random_num}")
#         self.add_score(random_num)
#         self.turn()
#         return random_num
#
#
# class ComputerPlayer(Player):  # Single Inheritance
#     def __init__(self):
#         super().__init__("Computer")
#
#     def comp(self):
#         print(f"\n{self._name}'s turn!")
#         print("Computer is Playing")
#         random_num=random.randint(1, 10)
#         print(f"Random number generated: {random_num}")
#         self.add_score(random_num)
#         self.turn()
#         return random_num
#
#
# class Manager:
#     def __init__(self):
#         self.player_a=None
#         self.player_b=ComputerPlayer()
#         self.cur_play=None
#         self.other_player=None
#         self.round_count=0
#
#     @staticmethod
#     def display_menu():
#         print()
#         print(" RANDOM NUMBER GAME")
#         print(">>>>>")
#         print("1. Start New Game")
#         print("2.View Current Scores")
#         print("3. Game Rules")
#         print("4. Exit Game")
#         print()
#
#     def switch(self):
#          self.cur_play, self.other_player = self.other_player, self.cur_play
#
#     def play_round(self):
#
#         print()
#         print(f"Round :{self.round_count}")
#         print(f"{self.cur_play.info()}")
#         print(f"{self.other_player.info()}")
#         number=self.cur_play.comp()
#         print(f" {self.cur_play.name} added {number} to score")
#         print(f"  {self.cur_play.name}'s new total: {self.cur_play.score}")
#         self.switch()
#
#     def start_game(self):
#         print()
#         print("WELCOME > To Random number game")
#         print()
#
#         name_a=input("Enter Player A's name: ")
#         self.player_a=HumanPlayer(name_a)
#         self.player_b=ComputerPlayer()
#
#         print(f"{name_a} vs {self.player_b.name}")
#         print("Each player gets 5 chances to generate random numbers (1-10)")
#         print("The numbers are added to their scores automatically")
#
#
#         self.cur_play=self.player_a
#         self.other_player=self.player_b
#         self.round_count = 1
#
#         while not (self.player_a.t_zero() and self.player_b.t_zero()):
#             if not self.cur_play.t_zero():
#                 self.play_round()
#                 self.round_count += 1
#             else:
#                 self.switch()
#
#         self.result()
#
#     def result(self):
#         print("FINAL GAME ResultS")
#         print("+++++++++++++++++++++++++++++++++")
#         print(f"\n{self.player_a.info()}")
#         print(f"{self.player_b.info()}")
#         print()
#
#         if self.player_a.score > self.player_b.score:
#             print(f"{self.player_a.name} is the winner")
#         elif self.player_b.score > self.player_a.score:
#             print(f"{self.player_b.name} is the winner")
#         else:
#             print("TIE")
#
#
#     def view_scores(self):
#         if self.player_a is None:
#             print(" No game started")
#             return
#         print(f"Player A :{self.player_a.info()}")
#         print(f"PLayer B:{self.player_b.info()}")
#
#
#     @staticmethod
#     def rules():
#         print("How to play Game :")
#         print("1. Each player gets exactly 5 turns")
#         print("2. On each turn,a random number (1-10) is generated")
#         print("3. The random number is automatically added to score")
#         print("4. Players alternate turns automatically")
#         print("5. After all 10 turns (5 each),final scores are calculated")
#         print("6. Player with highest score is the winner")
#
#
# class GameSystem:
#     def __init__(self):
#         self.manager=Manager()
#
#     def run(self):
#
#         while True:
#             self.manager.display_menu()
#             choice = input("Enter your choice (1-4): ")
#
#             if choice == '1':
#                 self.manager.start_game()
#
#             elif choice == '2':
#                 self.manager.view_scores()
#
#             elif choice == '3':
#                 self.manager.rules()
#
#             elif choice == '4':
#                 print("Thanks for playing Random Number Game")
#                 break
#
#             else:
#                 print("Invalid choice")
#
#
# game=GameSystem()
# game.run()
'''
#------------------------------------------------

#Librrary Management

from abc import ABC, abstractmethod

from datetime import date


def track_method(func):
    def wrapper(*args, **kwargs):
        print(f" Method Called : {func.__name__}")
        return func(*args, **kwargs)

    return wrapper


class MasterLibrary(ABC):

    @abstractmethod
    def b_issue(self):
        pass

    @abstractmethod
    def b_return(self):
        pass

    def greet(self):
        pass


class Library:
    blist = []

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


class Book(Library):
    def __init__(self, bid, bname, author):
        self.__author = author
        self.bid = bid
        self._bname = bname
        self._availability = True

    @property
    def availability(self):
        return self._availability

    @availability.setter
    def availability(self, status):
        self._availability = status

    @track_method
    def add_book(self, bid, bname, author):
        for i in Library.blist:
            if i[0] == bid:
                print("Book ID Already Exists")
                return
            elif i[1] == bname:
                print("Book Name Already Exists")
                return
        book = [bid, bname, author]
        Library.blist.append(book)
        print(f"Book '{bname}' added successfully")

    @track_method
    def del_book(self, bid):
        c = 0
        for i in Library.blist:
            if i[0] == bid:
                Library.blist.remove(i)
                c += 1
        if c > 0:
            print("Succesfully Deleted Book ")
        else:
            print("Failed to Delete Book")

    @track_method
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

    @track_method
    def b_issue(self, bid, mid, mname):
        Staff_Library.greet()
        c = 0
        for i in Library.blist:
            if i[0] == bid:
                if len(i) > 3:
                    print("Book already issued")
                    return
                idate = date.today()
                i.extend([mid, mname, idate])
                c += 1
        if c == 0:
            print("Book not Found")
        else:
            print("Book Issued to Staff")

    @track_method
    def b_return(self, bid):
        rdate = date.today()
        dur = 0
        for i in Library.blist:
            if len(i) == 6:
                if i[0] == bid:
                    dur = (i[5] - rdate).days
                    i.pop(5)
                    i.pop(4)
                    i.pop(3)
                    break
        if dur > 7:
            print(f"Collect Fine: ₹{dur * 100}")
        else:
            print("Returned with no fine")


class Student_Library(MasterLibrary, Book):
    def __init__(self, mid, mname, bid, bname, idate):
        Book.__init__(self, bid, bname, mname)
        self.mid = mid
        self.mname = mname
        self.idate = idate

    @staticmethod
    def greet():
        print("Welcome to Student Library")

    @track_method
    def b_issue(self, bid, mid, mname):
        Student_Library.greet()
        c = 0
        for i in Library.blist:
            if i[0] == bid:
                if len(i) > 3:
                    print("Book already issued!")
                    return
                idate = date.today()
                i.extend([mid, mname, idate])
                c += 1
        if c == 0:
            print("Book not Found")
        else:
            print("Book Issued to Student")

    @classmethod
    def discount(cls, a):
        discount_amount = a * 0.40
        final_amount = a - discount_amount
        print(f"Original Fine: ₹{a}")
        print(f"Student Discount (40%): ₹{discount_amount}")
        print(f"Final Amount: ₹{final_amount}")
        return final_amount

    @track_method
    def b_return(self, bid):
        rdate = date.today()
        dur = 0
        for i in Library.blist:
            if len(i) == 6:
                if i[0] == bid:
                    dur = (i[5] - rdate).days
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


system1 = LibrarySystem()
system1.run()