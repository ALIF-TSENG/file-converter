import sys
import os
import re
import datetime


def get_exe_directory():
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    else:
        return os.path.dirname(os.path.abspath(__file__))


def create_output_directory():
    exe_dir = get_exe_directory()
    base_dir = os.path.join(exe_dir, "files_converted")
    os.makedirs(base_dir, exist_ok=True)

    timestamp = datetime.datetime.now().strftime("%Y_%m_%d_%H%M%S")
    output_dir = os.path.join(base_dir, timestamp)
    os.makedirs(output_dir, exist_ok=True)

    return output_dir


def get_unique_filename(file_path):
    if not os.path.exists(file_path):
        return file_path

    base, ext = os.path.splitext(file_path)
    counter = 1

    while os.path.exists(f"{base}_{counter}{ext}"):
        counter += 1

    return f"{base}_{counter}{ext}"


def ensure_dir_exists(dir_path):
    if not os.path.exists(dir_path):
        os.makedirs(dir_path)


def is_excel_file(file_path):
    ext = os.path.splitext(file_path)[1].lower()
    return ext in [".xlsx", ".xls"]


def is_word_file(file_path):
    ext = os.path.splitext(file_path)[1].lower()
    return ext in [".doc", ".docx"]


def sanitize_filename(filename):
    invalid_chars = '<>:"/\\|?*'
    for char in invalid_chars:
        filename = filename.replace(char, "_")
    return filename


def get_base_name(file_path):
    return os.path.splitext(os.path.basename(file_path))[0]
