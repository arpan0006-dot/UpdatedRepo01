#PRACTICE FILE -ARPAN SHANDILYA -06-12-2025

# def as1(func):
    # def as2(*args,**kwargs):
    #     print("This line is printed using decorator")
    #     func(*args,**kwargs)
    #     print("Thank you for using ascii inside decorator")
    # return as2
#
# def ascii(a):
#     for ch in a:
#         print(f"The ascii value of {ch} is : {ord(ch)}")
#
# ascii("my name is arpan Shandilya")
#CONDITIONAL STATEMENTS
#30.	Validate a username:
#•	Must start with an alphabet
#•	Must contain no spaces
#•	Must be 5 to 15 characters long
'''
user1=input("Enter username to Validate: ")
cou= True
if len(user1) not in range (5,16): # check length
    print("Length is NOT Valid")
    cou=False
 #Check for first aplphabet
if user1[0].isalpha()==False:
    print("Does Not start with an alphabet") #used to check first character
    cou=False

if ' ' in user1: #Checking for space
    print("Should not have Space")
    cou=False

if cou is True:
    print("Username is VALID !")
else:
    print("Username is NOT VALID!")


#Check if a number is divisible by both 3 and 9.
num1= int(input("Enter a number: "))
if num1%3==0 and num1%9==0:
    print(f"{num1} is divisible by both 3 and 9")
else:
    print(f"{num1} is not divisible by both 3 and 9")

#Calculate BMI from height (cm) and weight (kg); classify as underweight (<18.5), normal (18.5-24.9), overweight (25-29.9), or obese (≥30).
h1= float(input("Enter height in cm: "))
w1=float(input("Enter weight in kg: "))

h2= h1/100 #height converted to meter
bmi=w1/(h2**2)

if bmi<18.5:
    cat= "Underweight"
elif 18.5<=bmi< 25:
    cat= "Normal"
elif 25<=bmi< 30:
    cat= "Overweight"
else:
    cat= "Obese"

print(f"BMI: {bmi} and  - {cat}")
#Input age and marital status ('single'/'married'); check discount eligibility (age >60 or (age ≥30 and married)).
age1=int(input("Enter age: "))
mar1=input("Enter marital status (single/married): ")
mar2=mar1.lower()
dis=False
if age1>29 and mar2== "married":
     dis=True
elif age1>59:
   dis=True
if dis==True:
   print("You are eligible for a discount!")
else:
    print("You are not eligible for a discount.")

#Input speed (km/h); classify as safe (<60), warning (60-80), or fine (>80).
sp1=float(input("Enter speed in km/h: "))

if sp1<60:
    st= "Safe"
elif sp1 in range(60,81):
    st= "Warning"
else:
    st="Charged with a Fine"

print(f"Status: {st}")

#Check leap year rules: divisible by 4, but not century unless by 400.
yeara=int(input("Enter a year: "))

if yeara% 400 ==0:
    print(f"{yeara} is a leap year")
elif yeara%100==0:
    print(f"{yeara} is not a leap year")
elif yeara%4 ==0:
    print(f"{yeara} is a leap year")
else:
    print(f"{yeara} is not a leap year")

#Input single digit (0-9); print English word (zero, one, etc.).
dig1=int(input("Enter a single digit (0-12): "))

wor1={0: "zero", 1:"one", 2:"two",3:"three", 4:"four",5:"five",6:"six",7:"seven",8:"eight",9:"nine",10:"ten",11:"eleven",12:"twelve"}

if dig1 in range (0,13):
    print(f"{dig1} is : {wor1[dig1]}")
else:
    print("Please enter a single digit in the range 0-12.")

#Input x,y coordinates; determine quadrant (Q1: x>0 y>0, Q2: x<0 y>0, etc.) or axis (if zero).
x=float(input("Enter x coordinate: "))
y=float(input("Enter y coordinate: "))
if x> 0 and y>0:
    print("Point is in Quadrant 1")
elif x <0 and y> 0:
    print("Point is in Quadrant 2")
elif x <0 and y <0:
    print("Point is in Quadrant 3")
elif x >0 and y<0:
    print("Point is in Quadrant 4")
elif x==0 and y==0:
    print("Point is at the origin")
elif x==0:
    print("Point is on the Y-axis")
else:
    print("Point is on the X-axis")

#Input marks in 3 subjects; check if all ≥35 (pass) and average ≥60 (distinction).
marA=int(input("Enter marks in subject 1: "))
marB=int(input("Enter marks in subject 2 :"))
marC=int(input("Enter marks in subject 3: "))

if marA>=35and marB>=35 and marC>= 35:
    avg=(marA+marB+marC)/3
    if avg>=60:
        print(f"Pass with Distinction (Average : {avg})")
    else:
        print(f"Pass (Average: {avg})")
else:
    print("You Failed")

#Classify number as positive even, positive odd, negative even, negative odd, or zero.
numn=int(input("Enter a number: "))
if numn> 0:
    if numn% 2==0 and numn!=0:
        print(f"{numn} is Positive and Even")
    else:
        print(f"{numn} is Positive and Odd")
elif numn<0:
    if numn%2==0 and numn!=0:
        print(f"{numn} is Negative and Even")
    else:
        print(f"{numn} is Negative  and Odd")
else:
    print("The number is Zero")

#Input hour (0-23); print greeting (0-11: morning, 12-17: afternoon, 18-23: evening).
tim1=int(input("Enter hour (0-23): "))
if 0 <=tim1< 12:
    print("Good Morning!")
elif 12 <=tim1< 18:
    print("Good Afternoon!")
elif 18 <=tim1< 24:
    print("Good Evening!")
else:
    print("Invalid hour Entered")

#Basic email validation: contains '@', '.' after '@', length >5.
e1=input("Enter email: ")
if len(e1)>5 and "@" in e1:
    ati=e1.index("@") #gives index position of @
    if "." in e1[ati::]:#checks from index of ati to the end of string
        print("Email is valid")
    else:
        print("Invalid email 'missing dot' after @")
else:
    print("Invalid email format")

#Input three angles; classify triangle as acute (all <90), right (one=90), or obtuse (one >90).
ang1= float(input("Enter angle 1: "))
ang2=float(input("Enter angle 2: "))
ang3=float(input("Enter angle 3: "))

if ang1+ang2+ ang3==180:
    if ang1<90 and ang2<90 and ang3<90:
        print("Triangle is Acute Angled")
    elif ang1==90 or ang2==90 or ang3==90:
        print("Triangle is Right Angle")
    else:
        print("Triangle is Obtuse Angele")
else:
    print("Invalid triangle")

#Check if number is between 100-200 inclusive, excluding 150.
n=int(input("Enter a number: "))
if 100<=n<=200 and n!=150:
    print(f"{n} is in valid range")
else:
    print(f"{n} is not in valid range")


#Input salary and service years; approve bonus if salary >50000 or service >10.
sall=float(input("Enter salary: "))
yos=int(input("Enter years of service: "))
if sall>50000 or yos>10:
    print("Bonus Approved!")
else:
    print("Bonus Not Approved")
#Input date (1-31), month (1-12); check if weekend (Sat/Sun) or simplified holiday.
dat1 =int(input("Enter date (1-31): "))
mon1=int(input("Enter month (1-12): "))

if dat1%7==5 or dat1%7==6:
    print("It's a weekend")
else:
    print("It's a weekday")

#Input two numbers; check if one is multiple of the other.
num1a=int(input("Enter first number: "))
num1b=int(input("Enter second number: "))
if num1a%num1b==0:
    print(f"{num1a} is a multiple of {num1b}")
elif num1b%num1a==0:
    print(f"{num1b} is a multiple of {num1a}")
else:
    print("Numbers are not multiples of one another")

#Input attendance percentage; eligible if ≥75, else ineligible.
atp=float(input("Enter attendance percentage: "))

if atp>=75:
    print("Eligible for exams")
else:
    print("Not eligible - attendance below 75%")

#Validate strong password: length ≥8, has upper/lower/digit, no spaces.
pas1= input("Enter password: ")
intu=any(c.isupper() for c in pas1)
intl=any(c.islower() for c in pas1)
intd=any(c.isdigit() for c in pas1)
ints= " " not in pas1

if len(pas1)>=8 and intu and intl and intd and ints: #checks all conditions for True
    print("Strong password")
else:
    print("Weak password - missing requirements")

#Input population and growth rate (%); classify as metro (pop >1M and growth >2%) or normal.
pop=float(input("Enter population in millions: "))
gr=float(input("Enter growth rate in percentage: "))

if pop>1 and gr>2:
    print("Metro City")
else:
    print("Normal City")

#Input water units and payment status (yes/no); discount: 0-50 none, 51-100 10%, >100 20% if on time.
ut=int(input("Enter units consumed: "))
ot=input("Paid on time (yes/no): ").lower() #can add lower function with input
if ut<=50:
    bill=ut*5
    dis1=0
elif ut<=100:
    bill=ut*7
    if ot=="yes":
      dis1=0.10
else:
    bill=ut*10
    if ot=="yes":
      dis1=0.20

print(f"Total Bill: ₹{bill-(bill*dis1)}")

#Input age; classify as child (<13), teen (13-19), adult (20-59), senior (≥60).
ageq=int(input("Enter age: "))

if ageq< 13:
    print("Child")
elif ageq<20:
    print("Teen")
elif ageq< 60:
    print("Adult")
else:
    print("Senior")

#Check if harshad number (divisible by sum of its digits).
num6=int(input("Enter a number: "))
n1=str(num6)
sum1=sum(int(d) for d in n1)
if num6%sum1==0:
    print(f"{num6} is a Harshad number")
else:
    print(f"{num6} is not a Harshad number")
'''
#Input 4-digit PIN; check if all digits even or all odd.
inp8=int(input("Enter your 4 digit PIN: "))

c=0
d=0
if len(inp8)==4:
 for i in inp8:
    if i%2==0:
        c=c+1
    else:
        d=d+1

else:
    print("Wrong PIN Length")
if d==4:
    print("All Numbers are ODD")
elif c==4:
    print("All Numbers are EVEN")
else:
    print("Mixed ODD and EVEN")


#Input score (0-100); print 'Excellent' (>95), 'Good' (80-94), 'Average' (50-79), 'Poor' (else).
sc=float(input("Enter exam score (0-100): "))
if sc> 95:
    print("Excellent")
elif sc>= 80:
    print("Good")
elif sc>= 50:
    print("Average")
else:
    print("Poor")
#Refined leap year: divisible by 4, not 100 unless 400.
y1=int(input("Enter a year: "))
if y1% 4 == 0:
    if y1%100== 0:
        if y1% 400==0:
            print(f"{y1} is a leap year")
        else:
            print(f"{y1} is not a leap year")
    else:
        print(f"{y1} is a leap year")
else:
    print(f"{y1} is not a leap year")

#Validate phone: exactly 10 digits, starts with 7/8/9.
ph=input("Enter phone number: ")
if len(ph)==10 and ph.isdigit() and ph[0] in "789":
    print("Valid phone number")
else:
    print("Invalid phone number")

#Input income/expense; check saving (income > expense*1.2) or overspending.
inc6=float(input("Enter monthly income: "))
exp=float(input("Enter monthly expense: "))
if inc6> exp* 1.2:
    sv=inc6-exp
    print(f"Good saver! Monthly savings: ₹{sv}")
else:
    print("Overspending")

#Input month (1-12); determine season (12-2: winter, 3-5: spring, 6-8: summer, 9-11: autumn).
sea1=int(input("Enter Month Number 1-12: "))
if sea1 in range(3,6):
    print("Season is spring")
elif sea1 in range(6,9):
    print("Season is summer")
elif sea1 in range(9,12):
    print("season is autumn")
else:
    print("Season is Winter")




