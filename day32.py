#PRCATICE FILE -22-12-2025 -ARPAN SHANDILYA

# list1=["Lucknow","Noida","Pune","Bangalore","Chennai"]
# list2=["Uttar Pradesh","Uttar Pradesh","Maharasthra","Karnataka","Tamil Nadu"]
# d1={ele:len(ele) for ele in list1}
# d2={k:(v for v in d1) for k in list1}
# print


# square = lambda x: x ** 2
# print(square(5))
#
# add = lambda x, y: x + y
# print(add(13, 4))
#
#
#
# is_even = lambda x: x % 2 == 0
# print(is_even(4))
# print(is_even(17))
# print(is_even(99))
#
# celsius_to_fahrenheit = lambda c:(c * 9/5)+32
# print(celsius_to_fahrenheit(0))
# print(celsius_to_fahrenheit(100))
# print(celsius_to_fahrenheit(123))

# num= [1, 12, 3, 4, 5, 8, 10,]
# squared=map(lambda x: x**2, num)
# print(list(squared))

# str1=['1', '2', '3', '4', '5']
# int1=list(map(int,str1))
# print(int1)


# num1=[11,22,333,100,88]
# doubled=list(map(lambda x: x * 2, num1))
# print(doubled)


# names=['arpan', 'vishnu', 'kaushal']
# uppercase1= list(map(str.upper,names))
# print(uppercase1)
# names2=['saloni','pradnya','gladish']
# uppercase2= list(map(lambda x: x.upper(), names2))
# print(uppercase2)
#

# list1=[11, 12, 13]
# list2= [41, 75, 63]
# sum_xy=list(map(lambda x, y: x + y, list1, list2))
# print(sum_xy)

# num1=[x for x in range(1,51)]
# even_numbers = list(filter(lambda x: x % 2 == 0, num1))
# print(even_numbers)
# odd_numbers = list(filter(lambda x: x % 2 != 0, num1))
# print(odd_numbers)
#
# num9=[1, 3, 5, 7, 9, 2, 4, 6, 8, 10]
# greater5 = list(filter(lambda x: x >5, num9))
# print(greater5)
# print(sorted(num9))
# print(sorted(num9, key=lambda x: num9.index(x)))
# print(num9.sort())

# students = [('Arpan', 85), ('Vishnu', 92), ('Gladish', 78),('Saloni', 66),('Pradnya', 22)]
# print(sorted(students, key=lambda x:x[0]))
# print(sorted(students, key=lambda x:x[0], reverse=True))
# print(sorted(students, key=lambda x:x[1], reverse=True))
# print(sorted(students, key=lambda x:x[1]))
#
#

# people=[
#     {'name': 'Arpan', 'age': 27},
#     {'name': 'Saloni', 'age': 30},
#     {'name': 'Vishnu', 'age': 23}]
# sorted_people=sorted(people, key=lambda x: x['age'])
# print(sorted_people)
# print(sorted(people,key=lambda x: x['age'], reverse=True))
# print(sorted(people,key=lambda x: x['name']))
#
#

# num1=[5, 2, 8, 1, 9, 3, 99, 100]
# descending=sorted(num1,reverse=True)
# print(descending)
#

# from functools import reduce
# num8=[1, 2, 3, 4, 5]
# pro8=reduce(lambda x, y: x * y, num8)
# print(pro8)

# from functools import reduce
# words=["Welcome",'to',"Qspiders","Digital","Learning"]
# string= reduce(lambda x, y: x + y,words)
# print(string)


# from functools import reduce
# numvers=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# total=reduce(lambda x, y: x + y, numvers)
# print(total)
#
# total=sum(numvers)
# print(total)

# num7=[2,4,7,18,22,11,17]
# mixed=sorted(map(lambda x: x*2, filter(lambda x: x % 2 == 0, num7)))
# print(mixed)


# from functools import reduce
# num6=[6,5,4,1]
# num3=reduce(lambda x, y: x + y, map(lambda x: x**2, num6))
# print(num3)
# print(reduce(lambda x, y: x + y, map(lambda x: x*2, num6)))
# print(reduce(lambda y,x: x + y, map(lambda x: x*2, num6)))

