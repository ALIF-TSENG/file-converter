import sys
import os
from tkinter import messagebox
from logger import Logger
from excel_converter import ExcelConverter
from word_converter import WordConverter
from progress_window import ProgressWindow
from about_window import show_about_window
from utils import create_output_directory


def main():
    if len(sys.argv) < 2:
        show_about_window()
        return

    file_list = sys.argv[1:]

    for i, f in enumerate(file_list):
        if not os.path.exists(f):
            messagebox.showwarning(
                "文件不存在", f"找不到文件:\n{f}\n\n请检查文件路径是否正确"
            )

    logger = Logger()
    output_dir = create_output_directory()

    excel_converter = ExcelConverter(logger, output_dir)
    word_converter = WordConverter(logger, output_dir)

    total_success = 0
    total_failed = 0
    error_messages = []

    while True:
        progress_window = ProgressWindow(file_list)

        for file_path in file_list:
            try:
                if os.path.splitext(file_path)[1].lower() in [".xlsx", ".xls"]:
                    output_files = excel_converter.convert(file_path)
                    for output_file in output_files:
                        progress_window.update_file_status(
                            file_path, "success", output_file
                        )
                        logger.info(f"转换成功: {output_file}", file_path)
                        total_success += 1

                elif os.path.splitext(file_path)[1].lower() in [".doc", ".docx"]:
                    output_file = word_converter.convert(file_path)
                    progress_window.update_file_status(
                        file_path, "success", output_file
                    )
                    logger.info(f"转换成功: {output_file}", file_path)
                    total_success += 1

                else:
                    message = f"不支持的文件类型: {os.path.basename(file_path)}"
                    progress_window.update_file_status(file_path, "failed")
                    progress_window.add_failed_file(file_path)
                    logger.warning(message, file_path)
                    total_failed += 1
                    error_messages.append(f"{message}")

            except Exception as e:
                error_msg = f"转换失败: {os.path.basename(file_path)}\n错误: {str(e)}"
                progress_window.update_file_status(file_path, "failed")
                progress_window.add_failed_file(file_path)
                logger.error(f"转换失败: {e}", file_path)
                total_failed += 1
                error_messages.append(error_msg)

        progress_window.show_completion()
        retry_files = progress_window.run()

        if retry_files:
            file_list = retry_files
        else:
            break

    if total_success > 0:
        completion_msg = f"✅ 转换完成！\n\n"
        completion_msg += f"成功: {total_success} 个文件\n"
        if total_failed > 0:
            completion_msg += f"失败: {total_failed} 个文件\n"
        completion_msg += f"\n输出目录:\n{output_dir}\n"
        completion_msg += f"日志位置:\n{logger.get_log_file_path()}"

        messagebox.showinfo("转换完成", completion_msg)

    elif total_failed > 0:
        error_msg = f"❌ 转换失败！\n\n"
        error_msg += f"失败文件: {total_failed} 个\n\n"
        error_msg += "错误详情:\n"
        for msg in error_messages[:3]:
            error_msg += f"• {msg}\n"
        if len(error_messages) > 3:
            error_msg += f"\n还有 {len(error_messages) - 3} 个错误...\n"
        error_msg += f"\n日志位置:\n{logger.get_log_file_path()}"

        messagebox.showerror("转换失败", error_msg)


if __name__ == "__main__":
    main()
