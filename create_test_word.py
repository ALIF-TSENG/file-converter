import os
from docx import Document
from docx.shared import Pt


def create_test_word():
    doc = Document()

    doc.add_heading("测试文档标题", 0)

    doc.add_heading("第一级标题", level=1)
    doc.add_paragraph("这是第一段文字，包含中文和English。")

    doc.add_heading("第二级标题", level=2)
    doc.add_paragraph("这是第二段文字，包含特殊符号：😊 → ∑ € ¥ $")

    doc.add_heading("第三级标题", level=3)
    doc.add_paragraph("列表测试：")

    p = doc.add_paragraph()
    p.add_run("• 项目1：第一个项目")
    p = doc.add_paragraph()
    p.add_run("• 项目2：第二个项目")

    doc.add_heading("表格测试", level=2)

    table = doc.add_table(rows=3, cols=3)
    table.style = "Table Grid"

    table.cell(0, 0).text = "姓名"
    table.cell(0, 1).text = "年龄"
    table.cell(0, 2).text = "城市"

    table.cell(1, 0).text = "张三"
    table.cell(1, 1).text = "25"
    table.cell(1, 2).text = "北京"

    table.cell(2, 0).text = "李四"
    table.cell(2, 1).text = "30"
    table.cell(2, 2).text = "上海"

    doc.add_paragraph("这是表格后的段落。")

    output_file = "test_word.docx"
    doc.save(output_file)
    print(f"创建测试Word文件: {output_file}")
    return output_file


if __name__ == "__main__":
    create_test_word()
