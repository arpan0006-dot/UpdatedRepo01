#PRACTICE FILE- 30-01-2025 -ARPAN SHANDILYA

import openpyxl

newfile=openpyxl.load_workbook(r"C:\Users\ARPAN\Downloads\Book1.xlsx")
sheet=newfile["Sheet1"]

# print(f"No of rows :{sheet.max_row} and number of Columns :{sheet.max_column}")
row=sheet.max_row
col=sheet.max_column

# for c in range (1,col+1):
#     for r in range(1,row+1):
#         print(sheet.cell(row=r,column=c).value)
#     print("______")
#
#
# for c in range (1,col+1):
#     for r in range(1,row+1):
#         print(sheet.cell(row=r,column=c).value,end=" ")
#     print("______")
#
#
# for r in range (1,row+1):
#     for c in range(1,col+1):
#         print(sheet.cell(row=r,column=c).value)
#     print("______")
#
#
# for r in range (1,row+1):
#     for c in range(1,col+1):
#         print(sheet.cell(row=r,column=c).value,end=" ")
#     print("______")
#
#
# sheet.cell(row=1,column=6).value="Grades"
# newfile.save(r"C:\Users\ARPAN\Downloads\Book1.xlsx")
#
# row1=sheet.max_row
# col1=sheet.max_column
#
# for r in range (2,row1+1):
#     for c in range (col1,col1+1):
#         sheet.cell(row=r,column=c).value="A+"
#
# newfile.save(r"C:\Users\ARPAN\Downloads\Book1.xlsx")
#
# print("File Saved Successfully")
#
# row2=sheet.max_row
# col2=sheet.max_column
#
# for r in  range(1,row2+1):
#     for c in range(1,col2+1):
#         print(sheet.cell(r,c).value,end=" ")
#     print("\n------")
#
#
print(0.1 + 0.2 == 0.3)