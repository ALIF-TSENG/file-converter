import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox


class ProgressWindow:
    def __init__(self, file_list):
        self.window = tk.Tk()
        self.window.title("文件转换进度")
        self.window.geometry("700x500")
        self.window.resizable(True, True)

        self.file_list = file_list
        self.total_files = len(file_list)
        self.completed_files = 0
        self.failed_files = []
        self.results = {}
        self.retry_mode = False

        self._create_widgets()
        self._update_progress()

    def _create_widgets(self):
        main_frame = ttk.Frame(self.window, padding="10")
        main_frame.grid(row=0, column=0, sticky="nsew")

        self.window.columnconfigure(0, weight=1)
        self.window.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(1, weight=1)

        title_label = ttk.Label(
            main_frame, text="文件转换进度", font=("Arial", 14, "bold")
        )
        title_label.grid(row=0, column=0, sticky=tk.W, pady=(0, 10))

        self.progress_label = ttk.Label(
            main_frame, text=f"进度: 0/{self.total_files}", font=("Arial", 10)
        )
        self.progress_label.grid(row=1, column=0, sticky=tk.W, pady=(0, 10))

        self.progress_bar = ttk.Progressbar(
            main_frame,
            orient="horizontal",
            mode="determinate",
            maximum=self.total_files,
        )
        self.progress_bar.grid(row=2, column=0, sticky="ew", pady=(0, 10))

        files_label = ttk.Label(
            main_frame, text="文件列表:", font=("Arial", 10, "bold")
        )
        files_label.grid(row=3, column=0, sticky=tk.W, pady=(0, 5))

        self.files_text = scrolledtext.ScrolledText(
            main_frame, height=15, width=80, wrap=tk.WORD
        )
        self.files_text.grid(row=4, column=0, sticky="nsew", pady=(0, 10))

        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=5, column=0, sticky=tk.E)

        self.retry_button = ttk.Button(
            button_frame, text="重试失败文件", command=self._retry_failed
        )
        self.retry_button.pack(side=tk.LEFT, padx=(0, 5))
        self.retry_button["state"] = "disabled"

        close_button = ttk.Button(button_frame, text="关闭", command=self._close)
        close_button.pack(side=tk.LEFT)

    def _update_progress(self):
        self.progress_label.config(
            text=f"进度: {self.completed_files}/{self.total_files}"
        )
        self.progress_bar["value"] = self.completed_files

    def update_file_status(self, file_path, status, output_path=None):
        status_symbol = "✓" if status == "success" else "✗"

        if status == "success":
            message = f"{status_symbol} 成功: {file_path}"
            if output_path:
                message += f"\n  → {output_path}"
            self.files_text.insert(tk.END, message + "\n")
            self.files_text.see(tk.END)
        else:
            message = f"{status_symbol} 失败: {file_path}"
            self.files_text.insert(tk.END, message + "\n")
            self.files_text.see(tk.END)

        self.completed_files += 1
        self._update_progress()

    def add_failed_file(self, file_path):
        self.failed_files.append(file_path)

    def _retry_failed(self):
        if not self.failed_files:
            return

        self.retry_mode = True
        self.failed_files_for_retry = self.failed_files.copy()
        self.failed_files.clear()

        self.files_text.insert(tk.END, "\n" + "=" * 50 + "\n")
        self.files_text.insert(tk.END, "开始重试失败文件...\n")
        self.files_text.insert(tk.END, "=" * 50 + "\n\n")

        self.window.quit()
        self.window.destroy()

    def _close(self):
        self.window.quit()
        self.window.destroy()

    def show_completion(self):
        self.files_text.insert(tk.END, "\n" + "=" * 50 + "\n")
        self.files_text.insert(
            tk.END,
            f"转换完成! 成功: {self.total_files - len(self.failed_files)}, 失败: {len(self.failed_files)}\n",
        )

        if self.failed_files:
            self.retry_button["state"] = "normal"
            self.files_text.insert(tk.END, f"\n失败文件:\n")
            for failed_file in self.failed_files:
                self.files_text.insert(tk.END, f"  - {failed_file}\n")
            self.files_text.insert(
                tk.END, "\n提示: 可以点击'重试失败文件'按钮重试转换失败的文件\n"
            )

        self.files_text.insert(tk.END, "=" * 50 + "\n")
        self.files_text.see(tk.END)

    def run(self):
        self.window.mainloop()
        return self.failed_files_for_retry if self.retry_mode else None
