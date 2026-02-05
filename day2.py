# num = int(input("Enter a number: "))
# if num == 0:
#     print(f"The Given Number {num} is Zero/Neutral number.")
# elif num % 2 != 0:
#     print(f"The Given Number {num} is an odd number.")
# else:
#     print(f"The Given Number {num} is even number.")


username = input("Enter your username: ")
if username == "TekPyramid":
    password = input("Enter your password: ")
    if password == "Pyramid":
        print("Hello, TekPyramid !")
    elif password == "Python":
        print("Hello, Python !")
    elif password == "Rahul":
        print("Hello, Rahul !")
    elif password == "Json":
        print("Hello, Json !")
    else:
        print("Invalid password")
elif username == "Python Practice":
    password = input("Enter your password: ")
    if password == "Practice":
        print("Hello, Python Practice !")
    else:
        print("Invalid password")
else:
    print("Invalid Username")