#PRACTICE FILE -05-01-2025 -ARPAN SHANDILYA

# new='''Singapore, officially the Republic of Singapore,
# is an island country and city-state in Southeast Asia.
#  Its territory comprises one main island, 63 satellite islands and islets, and one outlying islet. The country is about one degree of latitude (137 kilometres or 85 miles) north of the equator, off the southern tip of the Malay Peninsula, bordering the Strait of Malacca to the west, the Singapore Strait to the south along with the Riau Islands in Indonesia, the South China Sea to the east and the Straits 25-05-2025  of Johor along with the 21/05/2026 State of Johor in Malaysia to the north.'''
#
# import re
# print(re.search("islands",new))
#
# print(re.findall("islands",new))
# print(re.findall("island",new))
#
# print(re.findall(r"\d",new))
#
# print(re.findall("\d",new))
#
# print (re.findall("\w",new))
#
# print (re.findall("\w{4}",new))
#
# print(re.findall("\w{2}",new))
#
# print(re.findall("\W",new))
#
# print(re.findall("\D",new))
#
# print(re.match("Sing",new))
#
# print(re.match("Singapore",new))
#
# print(re.match("republic",new))
#
# print(re.findall("\d*",new))
#
# print(re.findall("\d{2}/\d{2}/\d{2,4}",new))
#
# print (re.finditer("\d",new))
#
# f=re.finditer("\d",new)
# print(f)
#
# print(list(re.findall("\d{1}",new)))
#
# print(list(re.findall("\d{2}",new)))
#
# print(list(re.findall("\d{3}",new)))
#
# print(list(re.findall("\d{4}",new)))
#
# print(re.findall("[0-9]",new))
#
# print(re.findall("[a-z]",new))
#
# print(re.findall("[A-Z]",new))
#
# print(re.findall("[aeiou]",new))
#
# print(list(re.finditer("[aeiou]",new)))
#
# print (re.findall(".",new))
#
#
#
#
# import csv
# with open("New1.csv","w",newline="") as var1:
#     w1=csv.writer(var1)
#     w1.writerow({"fname":"Arpan","lname":"Shandilya","city":"Singapore","Job":"QA-Engineer","Salary":"S$ 25000000"})
#
# with open("New1.csv","a",newline="") as g2:
#     var2=csv.writer(g2)
#
#
#     var2.writerow(
#         {"fname": "Shreyansh", "lname": "Jha", "city": "Singapore", "Job": "Test-Engineer", "Salary": "$ 7000000"})
#
#     var2.writerow(
#         {"fname": "Priya", "lname": "Sharma", "city": "Bangalore", "Job": "Software-Developer", "Salary": "₹ 1200000"})
#
#     var2.writerow({"fname": "Rajesh", "lname": "Kumar", "city": "Mumbai", "Job": "DevOps-Engineer", "Salary": "₹ 1500000"})
#
#     var2.writerow(
#         {"fname": "Ananya", "lname": "Verma", "city": "Hyderabad", "Job": "Data-Scientist", "Salary": "₹ 1800000"})
#
#     var2.writerow({"fname": "Vikram", "lname": "Singh", "city": "Dubai", "Job": "QA-Lead", "Salary": "AED 180000"})
#
#     var2.writerow(
#         {"fname": "Neha", "lname": "Gupta", "city": "Toronto", "Job": "Full-Stack-Developer", "Salary": "CAD 95000"})
#
#     var2.writerow({"fname": "Amit", "lname": "Patel", "city": "London", "Job": "Backend-Engineer", "Salary": "£ 75000"})
#
#     var2.writerow(
#         {"fname": "Sneha", "lname": "Desai", "city": "Sydney", "Job": "QA-Automation-Engineer", "Salary": "AUD 120000"})
#
#     var2.writerow({"fname": "Arjun", "lname": "Reddy", "city": "San-Francisco", "Job": "Software-Architect",
#                 "Salary": "USD 185000"})
#
#     var2.writerow({"fname": "Divya", "lname": "Nair", "city": "Berlin", "Job": "Frontend-Developer", "Salary": "€ 68000"})
#
#     var2.writerow(
#         {"fname": "Rohan", "lname": "Chopra", "city": "Singapore", "Job": "Technical-Lead", "Salary": "S$ 22000000"})
#
# with open("New1.csv","r",newline="") as g2:
#     r1=csv.reader(g2)
#     for i in r1:
#         for j in i:
#             print(i,j)
#
#     for i in r1:
#         print(dict(i))
#
#     r2=g2.read()
#     print(r2)
#
#     print("Using DictReader")
#
#     r3=csv.DictReader(g2)
#     for i in r3:
#         print(i)




import re
check=r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@#$%^&*].{10,20})$"
inp=input("Enter the Password :")
print (bool(re.match(check,inp)))