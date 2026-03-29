import tkinter as tk
from tkinter import ttk, messagebox


class AboutWindow:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("文件转换工具 - 使用说明")
        self.window.geometry("550x500")
        self.window.resizable(False, False)

        # 居中显示
        self.center_window()

        self._create_widgets()

    def center_window(self):
        """将窗口居中显示"""
        self.window.update_idletasks()
        width = self.window.winfo_width()
        height = self.window.winfo_height()
        x = (self.window.winfo_screenwidth() // 2) - (width // 2)
        y = (self.window.winfo_screenheight() // 2) - (height // 2)
        self.window.geometry(f"{width}x{height}+{x}+{y}")

    def _create_widgets(self):
        main_frame = ttk.Frame(self.window, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # 标题
        title_label = ttk.Label(
            main_frame, text="📄 文件转换工具", font=("Microsoft YaHei UI", 18, "bold")
        )
        title_label.grid(row=0, column=0, sticky=tk.W, pady=(0, 20))

        # 版本信息
        version_label = ttk.Label(
            main_frame, text="版本 1.0", font=("Microsoft YaHei UI", 9)
        )
        version_label.grid(row=1, column=0, sticky=tk.W, pady=(0, 30))

        # 使用说明
        instruction_frame = ttk.LabelFrame(main_frame, text="📖 使用说明", padding="10")
        instruction_frame.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=(0, 15))

        instruction_text = """1. 将Excel或Word文件拖到此程序图标上即可转换
2. 支持批量拖拽多个文件
3. 转换后的文件保存在原文件同目录
4. 转换完成后会弹出提示"""

        instruction_label = ttk.Label(
            instruction_frame,
            text=instruction_text,
            font=("Microsoft YaHei UI", 10),
            wraplength=460,
        )
        instruction_label.grid(row=0, column=0, sticky=tk.W)

        # 支持的格式
        format_frame = ttk.LabelFrame(main_frame, text="📋 支持的格式", padding="10")
        format_frame.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=(0, 15))

        format_text = """📊 Excel 文件：
   • .xlsx → CSV (逗号分隔值)
   • .xls  → CSV (逗号分隔值)

📝 Word 文件：
   • .docx → Markdown (文本格式)
   • .doc  → Markdown (文本格式，需安装Word)"""

        format_label = ttk.Label(
            format_frame,
            text=format_text,
            font=("Microsoft YaHei UI", 10),
            wraplength=460,
        )
        format_label.grid(row=0, column=0, sticky=tk.W)

        # 注意事项
        note_frame = ttk.LabelFrame(main_frame, text="⚠️ 注意事项", padding="10")
        note_frame.grid(row=4, column=0, sticky=(tk.W, tk.E), pady=(0, 20))

        note_text = """• 旧格式 .doc 文件需要系统安装 Microsoft Word
• 文件名包含特殊字符可能导致转换失败
• 转换后的文件会保留原始数据格式
• 错误日志保存在程序目录的 log 文件夹"""

        note_label = ttk.Label(
            note_frame,
            text=note_text,
            font=("Microsoft YaHei UI", 10),
            wraplength=460,
            foreground="red",
        )
        note_label.grid(row=0, column=0, sticky=tk.W)

        # 按钮
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=5, column=0, sticky=tk.E)

        close_button = ttk.Button(
            button_frame, text="确定", command=self.close, width=15
        )
        close_button.pack()

    def close(self):
        self.window.quit()
        self.window.destroy()

    def run(self):
        self.window.mainloop()


def show_about_window():
    """显示使用说明窗口"""
    about = AboutWindow()
    about.run()


if __name__ == "__main__":
    show_about_window()
