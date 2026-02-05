#Practice file PYTHON -05-12-2025 ARPAN SHANDILYA
'''
def cal(a,b,c):
    if b=="+":
      return a+c
    elif b=="-":
      return a-c
    elif b=="*":
      return a*c
    elif b=="/":
        if c==0:
            print("cannot be divided by Zero")
        else:
            return a/c


print(cal(2,"-",1)) #Positional arguments
print(cal(a=25,c=25,b="*")) #keyword asrguments


#45. Create a dictionary of character frequencies from a string.
def chard(func):
    def inner(*args):
        print("Decorator Function is running")
        print(func(*args))
    return inner
@chard
def charf(s):
    new={}
    for char in s:
        if char in new:
            new[char]+=1 #if character is already present in the dictuionary it increments the value of that character
        else:
            new[char]=1 #adds new character key and initial value of 1
    return new

charf("Hello Howie how are you")

#46. Check if a list has duplicates using a for loop.
def dupd(func):
    def inner(*args,**kwargs):
        print(f"Whether the list contains duplicates ?: {func(*args,**kwargs)}")
        print("The above statemnt was completed using a decorator function")
    return inner
@dupd
def dup(lst):
    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            if lst[i]==lst[j]:
                return True
    return False

dup([1,2,2,5,6,7,8,8,9])

#47. Merge two lists into a single list using for.
def decolst(func):
    def inner(*args,**kwargs):
        print(f"The Merged list is: {func(*args,**kwargs)}")
        print("The above line is completed using decorator function")
    return inner
@decolst
def mergelst(a,b):
    new=[]
    for i in a:
        new.append(i)
    for j in b:
        new.append(j)

    return new

mergelst([1,2,2,5,6,7,8,8,9],["orange","pineapple","apple","melon"])

#48. Replace all vowels in a string with '*'.
def repstar(a):
    new=""
    for i in a:
        if i in "AEIOUaeiou":
            new+="*"
        else:
            new+=i
    return new

print(repstar("Hello to this new world"))


#49. Create a list of factorials for numbers 1 to 10.
def factorial(n):
    result = 1
    if n==0 or n==1:
        return 1
    for i in range(2,n+1):
        result*=i
    return result
print(factorial(10))
print(factorial(6))
print(factorial(5))
#50. Print elements at alternate positions in a list.
def decalt(func):
    def inner(*args,**kwargs):
        print("Decorator function is printing this line and the line below")
        print(f"Alternate elements of list are :{func(*args,**kwargs)}")
    return inner
@decalt
def altere(lst):
    res=[]
    for i in range(0,len(lst),2):
        res.append(lst[i])
    return res

altere([1,2,3,4,5,6,7,8,9,10])
'''
# 1. What is a function in Python? Why do we use them?
# Answer Function in python is an oraganised block of reuasable code that is used to perform a specificic
# task .Function can be written once for a task and can be called again and again to perform that task making our program code short
# and easier to manage.

#2. Write a Python function that returns the square of a number.
# def square(a):
#     return a*a
#
# print(square(4))

#3. Explain the difference between:
#•	Function definition : Function is defined by using def keyword in python along with a function name followed by parenthesis and a colon anything writen below this line is function body.
# •	Function call  : Function is called by writing the function name and followed by parenthesis which contains arguments if any.

# 4. What are positional and keyword arguments? Give examples.
#Positional Arguments :These are arguments that we pass during function call and are automatically assigned to the declared parameters at the time of function definition
#def yahoo(a,b,c):
 #   print("a+b+c")

#yahoo(2,3,4)
#Keyword arguments
#yahoo(c=4,a=8,b=9) This is keyword argument, here we are giving the key and the value of that key ,it is not automatically assigned in the order it is declared at the time of function definition.

# 5. What is a default argument? Write a function that demonstrates default parameters.
#def info(name,place,pincode=284001):
 #   print(f"Name :{name} PLace :{place} Pincode :{pincode}")

#info("Arpan","Noida")    #here pincode=284001 is a default argument ,that w

# 6. Write a function is_even(n) that returns True if a number is even.
# def is_even(n):
#     if n%2==0:
#         return True
#     else:
#         return False
#
# print(is_even(5))
# print(is_even(6))

# 7. What is variable-length argument *args? Write an example.
#variable length arguments are used to store multiple values in one variable a concept that is known as packing
#variable length argument *args stores the values in the form of tuple.

# 8. What does return do in a function? What happens if a function has no return statement?
#return is a keyword that is used to return a value from the function .After returning the value lines written below the return keyword are not executed .

# 9. What is a higher-order function? Give an example in Python.
#A higher-order function is a function that either takes one or more functions as arguments,or returns a function as a result
# def newf(func):
#      def inner(*args,**kwargs):
#          print(f" Higher Function {func(*args,**kwargs)}")
#      return inner
#
# @newf
# def oper(a,b):
#     return a+b
#
# newf(6,8)

# 10. What is a lambda function? Rewrite this function using lambda:
#A lambda function is an anonymous function defined with the lambda keyword. It's a quick way to create small, unnamed functions.
# Original function
# def add(a, b):
#     return a + b
#
# Using lambda
# add = lambda a, b: a + b
#
# print(add(5, 3))
# def add(a, b):
#     return a + b
# 11. Write a decorator that prints “Function started” before a function runs.
def deco(func):
    def inner(*args,**kwargs):
        print("Function started")
        func(*args,**kwargs)
    return inner
@deco
def prt(a,b):
    print(a*b)


# 12. Explain what closures are. Give an example.

# def make():
#     count = 0
#     def increment():
#         nonlocal count  # Access outer variable
#         count+=1
#         return count
#     return increment
#
# c=make()
# print(c())
# print(c())
# print(c())

# 13. What does functools.wraps do in a decorator? Why is it important?
#functools.wraps preserves the metadata of the original function (name, docstring, etc.).
#def good_decorator(func):
 #   @functools.wraps(func) its used between inner and outer function.
   # def wrapper(*args, **kwargs):

# 14. Write a decorator that measures the execution time of a function.

# 15. Write a decorator that only allows a function to run if the user is an admin:
# @admin_only
# def delete_database():
#     pass
# def admin_only(func):
#     def wrapper(*args, **kwargs):
#             print("f Permission Error User :'{user}' is not an admin!")
#         return func(*args,**kwargs)
#     return wrapper
# @admin_only
# def delete_database(user):
#     return f"{user} deleted the database"
#
# delete_database("Arpan")
# 16. Explain how nested decorators work. Provide an example.

# 17. Write a parameterized decorator that repeats a function N times.
# Example use:
# @repeat(n=3)
# def greet():
#     print("Hello!")
# 18. How can a decorator accept arguments? Show the complete syntax.
# 19. Write a decorator that caches (memoizes) the results of a function.
# 20. Can decorators be applied to class methods? Demonstrate with an example.
# 21. Write a decorator that logs function arguments and return values to a file.
# 22. Explain the difference between:
# •	function decorators
# •	class decorators
# Provide code examples.
#
#
# 23. Write a decorator that logs the name of the function being executed, along with its execution time.
# 24. Create a decorator @validate_types that checks whether the input arguments match specified types. Example:
# @validate_types(int, int)
# def add(a, b):
#     return a + b
# If types don’t match → raise a TypeError.
# 25. What are closures? Write a closure that keeps track of how many times a function has been called.
# 26. Write a function that returns another function which multiplies a given number by a predefined factor. (Higher-order function)
# Example:
# double = multiplier(2)
# print(double(10))  # 20
# 27. Without using built-in functions, write a decorator @suppress_errors that catches any exception and returns "Error suppressed" instead.
# 28. Write a decorator that ensures a function is only executed once. Subsequent calls should return the first result.
# (Hint: caching)
# **29. Explain the difference between *args, kwargs in decorators, and why decorators generally need to accept both.
# 30. Write a parameterized decorator @retry(n) that retries a function n times if it raises an exception.
# Example:
# @retry(3)
# def unstable():
#    	 ...
# 31. Implement a decorator that enforces rate-limiting:
# •	A function can only run once every X seconds.
# •	If called too soon, it should wait until enough time has passed.
# 32. Write a memoization decorator that works for functions with:
# •	positional arguments
# •	keyword arguments
# •	unhashable arguments like lists (hint: convert them to tuples)
# This is harder than typical memoization.
# 33. Implement a decorator that prints a function’s call stack (using inspect module).
# Useful for debugging recursive functions.
# 34. Build a decorator that transforms any function into an asynchronous function (async def), running inside a thread.
# (Hint: use concurrent.futures.ThreadPoolExecutor)
# 35. Write a decorator that checks whether the function being called has a docstring.
# •	If missing → raise an exception
# •	If present → execute normally
# 36. Create a decorator that automatically retries a function with exponential backoff:
# Wait times: 1s, 2s, 4s, 8s…
# 37. Implement a @pipeline decorator that chains multiple functions together. Example:
# @pipeline
# def process(data):
#     return step3(step2(step1(data)))
# But you must instead implement pipeline as:
# @pipeline(step1, step2, step3)
# def process(data):
#     return data
# 38. Write a decorator that performs argument validation based on annotations. Example:
# @enforce_types
# def greet(name: str, age: int):
#  	   ...
# If age is not an int → error.
# 39. Build a decorator that transforms a recursive function into an iterative version automatically.
# (This is extremely challenging — useful for tail recursion.)
# 40. Write a decorator that profiles:
# •	number of calls
# •	total execution time
# •	average execution time
# (Hint: store metrics in function attributes)
# 41. Create a decorator that allows a function to run only between certain time ranges, e.g., 9AM–5PM.
# 42. Write a decorator that implements dependency injection.
# Example:
# @inject(database=db, cache=cache_system)
# def handler(database, cache):


#CONDITIONAL STATEMENTS
#30.	Validate a username:
#•	Must start with an alphabet
#•	Must contain no spaces
#•	Must be 5 to 15 characters long

# user1=input("Enter username to Validate: ")
# cou= True
# if len(user1) not in range (5,16): # check length
#     print("Length is NOT Valid")
#     cou=False
# Check for first aplphabet
# if user1[0].isalpha()==False:
#     print("Does Not start with an alphabet") #used to check first character
#     cou=False
#
# if ' ' in user1: #Checking for space
#     print("Should not have Space")
#     cou=False
#
# if cou is True:
#     print("Username is VALID !")
# else:
#     print("Username is NOT VALID!")
#
#
#Check if a number is divisible by both 3 and 9.
# num1= int(input("Enter a number: "))
# if num1%3==0 and num1%9==0:
#     print(f"{num1} is divisible by both 3 and 9")
# else:
#     print(f"{num1} is not divisible by both 3 and 9")
#
#Calculate BMI from height (cm) and weight (kg); classify as underweight (<18.5), normal (18.5-24.9), overweight (25-29.9), or obese (≥30).
# h1= float(input("Enter height in cm: "))
# w1=float(input("Enter weight in kg: "))
#
# h2= h1/100 #height converted to meter
# bmi=w1/(h2**2)
#
# if bmi<18.5:
#     cat= "Underweight"
# elif 18.5<=bmi< 25:
#     cat= "Normal"
# elif 25<=bmi< 30:
#     cat= "Overweight"
# else:
#     cat= "Obese"
#
# print(f"BMI: {bmi} and  - {cat}")
# Input age and marital status ('single'/'married'); check discount eligibility (age >60 or (age ≥30 and married)).
# age1=int(input("Enter age: "))
# mar1=input("Enter marital status (single/married): ")
# mar2=mar1.lower()
# dis=False
# if age1>29 and mar2== "married":
#      dis=True
# elif age1>59:
#    dis=True
# if dis==True:
#    print("You are eligible for a discount!")
# else:
#     print("You are not eligible for a discount.")
