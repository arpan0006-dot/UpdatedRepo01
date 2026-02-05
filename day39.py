#PYTHON PRACTICE -30-12-2025 -ARPAN SHANDILYA

def simple():
    pass

print(simple())

print("Hello World")
def new():
    yield

print(new())

def new1():
    print("This is Generator Function")
    yield "generator 1"
    yield "generator 4"
    yield "generator 3"
    return "generator 2"
print(new1())

n1=iter(new1())
print(next(n1))

print("hello python")
print()
for i in n1:
    print(i)

n2=iter(new1())
print(next(n2))
print(next(n2))

def new3():
    yield "[1,2,3,4,5]"
    yield {1:2,3:4,5:6,7:8}
    yield (6,7,8,9,10)
    yield ("arpan","python","noida")
    yield "Hello World"

print()

ne2=iter(new3())
print(next(ne2))
print(next(ne2))
print(next(ne2))
print(next(ne2))

print(next(n2))
print()
print(next(ne2))


list1=[1, 2, 3, 4, 5]
string1="hello"
tuple1=(10, 20, 30)



list2=[10,20,30,40,50,60,70]
new3=iter(list2)

print(next(new3))
print(next(new3))
print(next(new3))
print(next(new3))
print(next(new3))
print(next(new3))

list4=[i for i in range(1,50) if i%2==0]
print(list4)

new6=iter(list4)
print(next(new6))
print(next(new6))
print(next(new6))
print(next(new6))
print(next(new6))
print(next(new6))
print(next(new6))







