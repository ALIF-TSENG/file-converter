import os
from datetime import datetime
import traceback
import sys


class Logger:
    def __init__(self):
        self.log_dir = os.path.join(
            os.path.dirname(
                sys.executable
                if getattr(sys, "frozen", False)
                else os.path.abspath(__file__)
            ),
            "log",
        )
        self._ensure_log_dir()
        self.log_file = self._create_log_file()

    def _ensure_log_dir(self):
        if not os.path.exists(self.log_dir):
            os.makedirs(self.log_dir)

    def _create_log_file(self):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        log_path = os.path.join(self.log_dir, f"converter_{timestamp}.log")
        return log_path

    def _write_log(self, level, message, file_path=None):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file_info = f"[{file_path}]" if file_path else ""
        log_line = f"[{timestamp}] [{level}] {file_info} {message}\n"

        with open(self.log_file, "a", encoding="utf-8") as f:
            f.write(log_line)

        if level == "ERROR":
            error_trace = traceback.format_exc()
            with open(self.log_file, "a", encoding="utf-8") as f:
                f.write(error_trace + "\n")

        return log_line

    def info(self, message, file_path=None):
        return self._write_log("INFO", message, file_path)

    def warning(self, message, file_path=None):
        return self._write_log("WARNING", message, file_path)

    def error(self, message, file_path=None):
        return self._write_log("ERROR", message, file_path)

    def get_log_file_path(self):
        return self.log_file
