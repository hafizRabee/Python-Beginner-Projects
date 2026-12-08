
from openpyxl import Workbook

workbook = Workbook()
sheet = workbook.active
sheet.title = "Students"

sheet.append(["Name", "Age", "Grade"])
sheet.append(["Ali", 20, "A"])
sheet.append(["Ahmed", 21, "B"])
sheet.append(["Sara", 19, "A"])

workbook.save("students.xlsx")

print("Excel file created successfully!")
