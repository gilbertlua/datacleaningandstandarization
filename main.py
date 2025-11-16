import sys
from data_formating import DataFormating
from excel_manager import ExcelManager

class Program:

    def __init__(self):
        pass

    def start_normalize_date():
        pass

TARGET_FORMAT = "%Y-%m-%d %H:%M:%S"
result = ExcelManager("demo.xlsx").read_columns("A", "Sheet1")
normalize = DataFormating().date_formating(result,TARGET_FORMAT)

for dateresult in normalize:
    print(dateresult)