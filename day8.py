#PRACTICE FILE -ARPAN SHANDILYA- 25-11-2025

newl=[12,15,91,42,66,12,44,44,44]
newa=['arpan',6,14.2,9,(1,2,3)]
print (newl)
print (newl[0]) #list indexing
print (newl[1])
print (newl[-1])
print (newl[-2])
print (newa)
print (newa[0])
print (newa[1])
print (newa[-1])
print (newa[4])
print (newl[1:3]) #list slicing
print (newl[1:3][::-1])
print (newl[::2])
print (newl[1:8])
print (newl[0:8:2])
print (newa)
print (newa[-3:-1])
newl3=newl+newa
print (newl3) #concatenation
newl4=newa*3
print (newl4)  #Repetition
print (len(newa)) #to get length of list

news="Hi my name is Arpan"
new1=news.split() # to split a string
print (new1)
new2=news.split("my") #splits string from my
print (new2)

newa.append(4)  #Lists are mutable ,no need to store in second variable
print (newa)
newa.append('noida') #adds one value at a time at the end of list
print (newa)

newl.extend([88,99,77]) #can pass multiple values as list
print (newl)
newa.extend(newl) #we can pass a list variable in extend too
print (newa)

newl5=[11,12,99,55,88,44,66,71]
newl5.insert(2,"hello")  #to insert a value in a list at before mentioned index no.
print (newl5)
newl5.insert(0,"name")
print (newl5)
newl5.pop() #deletes the value at the end of the list
print (newl5)
newl5.pop(2)  #deletes value at index no.2
print (newl5)

newa.remove("arpan") #used to remove value by giving value in argument
print (newa)
newa.remove((1,2,3)) #removes a tuple
print (newa)
newa.remove(44) #removes first occurence of 44
print (newa)
newa.remove("noida")
print (newa)
print(newa.count(44)) #counts the occurence of this data in list

#only homogenous data can be sorted
newa.sort() #to sort in ascending order
print (newa)
newa.sort(reverse=True)  #to sort in descending order
print (newa)

newb=['Brahma','Vishnu','Mahesh','Ramayana']
newb.reverse()
print (newb) #reverses the list

newc=newb.copy() #copies data of one list to another
print (newc)
newc.reverse()
print (newc)
print (newb)
print (newb.count('Brahma'))
newb.insert(0,'Brahma')
print (newb)
print (newb.count('Brahma'))

newc.clear() #used to clear all the contents of the list
print (newc) #List is empty hence returns default

newb.sort() #we can sort strings too
print (newb)
newb.sort(reverse=True)
print (newb)
newb.append('Vishnu')
print (newb)
print(newb*2)
newb.remove('Vishnu') #removes first occurence
print (newb)

newd=['New York','Paris','London','New Delhi']
newd.sort() #we can sort strings too
print (newd)
newd.sort(reverse=True)
print (newd)
newd.append('Mumbai')
newd.append((1,2,14.2,'Colombo'))
print (newd)
print(newd*2)
newd.remove('New Delhi') #removes first occurence
print (newd)

newe=['Arpan',27,'Mohit',30,'Sohit',33]

print (newe)
newe.append('Mumbai')
newe.append(('Vinod',25))
print (newe)
print(newe*3)
newe.remove('Sohit') #removes first occurence
print (newe)
newe.remove('Arpan') #removes first occurence
print (newe)
newe.remove(('Vinod',25)) #removes first occurence of tuple
print (newe)
newe.pop()
print (newe)
newe.pop(2)
print (newe)
print(len(newa))

#create a list of your favorite foods
food=["orange","banana","apple","walnuts","cashews"]
#add a food to the list
food.append("almonds")
print (food)
food.append("pear")
print (food)
#replace item at second place with new item
food[1]='melon'
print (food)

#store first three items in a slice

food1=food[0:3]
print (food1)

#sort the list
food.sort() #ascending order
print (food)
food.sort(reverse=True) #descending order
print (food)

food3=['Dosa','Idli','Appam','Paniyaram','Chutney']
print(food3.index('Paniyaram'))
print(food3.index('Dosa'))
food3[0]='Pongal'
print (food3)

#Question from mam

t = [("rahul","vishnu"),["arpan","pradnya","gladish"],["komal"],1,2.5]
print(t[1])
print(t[0])
print(t[3])

#fetch h of vishnu
print(t[0][1][3])
print(t[1][2])
#fetch r of arpan
print(t[1][1][1])
#fetch i of gladish
print(t[1][2][4])