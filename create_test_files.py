import os
import openpyxl
from datetime import datetime


def create_test_excel():
    wb = openpyxl.Workbook()
    ws = wb.active

    ws.title = "测试表1"

    ws["A1"] = "姓名"
    ws["B1"] = "日期"
    ws["C1"] = "数字"
    ws["D1"] = "特殊字符"

    ws["A2"] = "张三"
    ws["B2"] = datetime(2024, 1, 15)
    ws["C2"] = 1234567890123456
    ws["D2"] = "测试😊符号→∑€"

    ws["A3"] = "李四"
    ws["B3"] = datetime(2024, 2, 20)
    ws["C3"] = 0.0000012345
    ws["D3"] = "Hello World"

    ws2 = wb.create_sheet("测试表2")
    ws2["A1"] = "产品"
    ws2["B1"] = "价格"
    ws2["A2"] = "苹果"
    ws2["B2"] = 5.99

    output_file = "test_excel.xlsx"
    wb.save(output_file)
    print(f"创建测试Excel文件: {output_file}")
    return output_file


if __name__ == "__main__":
    create_test_excel()
