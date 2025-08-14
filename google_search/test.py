# from openpyxl import load_workbook
#
# wb = load_workbook("test_data.xlsx")
# print(wb.sheetnames)


import os
print(os.path.abspath("test_data.xlsx"))
print(os.path.exists("test_data.xlsx"))
