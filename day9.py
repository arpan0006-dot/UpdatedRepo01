#PRACTICE ARPAN SHANDILYA 26-11-25

tup1=(1,2,3,("Arpan","Noida"),"Delhi")
print(tup1.index(1)) #searches for index of the value in tuple
print(tup1[0])
print(tup1[1])
print(tup1[3][1])
print(tup1[3])
print(tup1.index("Delhi"))#searches for index of the value in tuple
print(tup1.index(("Arpan","Noida")))

tup2=("Mumbai","London",["Paris","London","London","Toronto","Osaka"],24,24,24,("Tokyo","Osaka","London","Kyoto"))
print(tup2)
print(tup2.count("London")) #counts the value occuring directly inside tuple
print(tup2[2].count("London"))
print(tup2.count(24))
print(tup2[6].count("London"))
print(tup2[6].count("Osaka"))
print(tup2[2].count("Osaka"))
print(tup2[6].count("Kyoto"))
print(tup2.count("Osaka")) #cannot search directly inside sub tuple or sub list
print(len(tup2[6])) #we can use len function to get the length of tuple inside tuple.
print(len(tup2[2])) #we can use len function to get the length of list inside tuple.
print(len(tup2)) #we can use len function to get the length of tuple entries
print(tup2[1])
print(tup2[2])
print(tup2[2][2])
print(tup2[2][3])
print(tup2[3])
print(tup2[6]) #to print last value we use indexing length-1



#String formatting

print('''Here are three thoughts:\n 1. "Courage is not the absence of fear."\n 2. \'Wisdom begins in wonder.\' \n 3. Remember: Python supports triple quotes (""" """).''')


#Sets

s1={1,2,3,("hello","world"),"arpan"}
print(s1)
#add function
s1.add("shandilya") #we can add string in sets
print(s1)
s1.add(("noida","qspiders")) #we can add tuple in sets
s1.add(20) #we can add integers in sets
s1.add(3.14) #we can add float in sets
s1.add(2+3j) #we can add complex numbers in sets

print(s1)
s2={2,3,4,44,6,66,41,10}
print(s2)
s3={2,3,44,55,66,41}
print(s3)
s3.update([6,10,1,8,"Arpan"])
print(s3)
s3.remove (55)
print(s3)
s3.discard("Arpan")
print(s3)
print(s1)
print(f"Removed this from s1 using pop :{s1.pop()}")
print(s1)
print(f"Removed this from s1 using pop :{s1.pop()}")
print(s1)
s1d=s1.pop()
print(f" Removed this using pop by storing in s1d variable {s1d}")
print(f"Removed this from s1 using pop: {s1.pop()}")
print(s1)

print(s1|s2) #Union method
print(s1.union(s2))
print(s1|s2|s3)
print(s1&s2) #intersection
print(s1.difference(s2)) #difference
print(s2.difference(s1))
print(s1-s2)
print(s2-s1)
print(s1-s3)
print(s3-s1)
print(s1.symmetric_difference(s2))
print(s2.symmetric_difference(s1))
print(s2^s3)
print(s1^s1)
print(s1^s3)
s4={1,2,3,4,"mumbai","bombay","delhi"}
print(s4)
s5={1,2,3}
s6=s4.union(s5)
print(s6) #does not print duplicate values
print(s5)
print(s5.issubset(s4)) #subset and superset methods
print(s4.issubset(s5))
print(s4.issuperset(s5))
print(s5.issuperset(s4))
print(s4.issuperset(s1))
print(s3.issubset(s1))
print(s1.issubset(s3))
print(s5.issubset(s1))
print(s1.issubset(s5))
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5,6}
print(set1.difference_update(set2))
print(set1)
set3={"arpan","shandilya"}
set4={"noida","arpan"}
set1.symmetric_difference_update(set2)
print(set1)
set3.symmetric_difference_update(set4)
print(set3)
set3.intersection_update(set4)
print(set3)
set4.intersection_update(set3)
print(set4)
set5=set1.copy #copy method
print(set5)
print(set1.isdisjoint(set2)) #checks for common elements if found then result is false
print(set2.isdisjoint(set1))
