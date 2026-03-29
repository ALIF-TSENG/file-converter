import os
import csv
import openpyxl
import datetime as dt
import xlrd
from decimal import Decimal
from openpyxl.styles import numbers
from utils import get_unique_filename, get_base_name
from logger import Logger


class ExcelConverter:
    def __init__(self, logger=None, output_dir=None):
        self.logger = logger or Logger()
        self.output_dir = output_dir

    def convert(self, file_path):
        try:
            ext = os.path.splitext(file_path)[1].lower()

            if ext == ".xlsx":
                return self._convert_xlsx(file_path)
            elif ext == ".xls":
                return self._convert_xls(file_path)
            else:
                raise ValueError(f"不支持的Excel文件格式: {ext}")

        except Exception as e:
            self.logger.error(f"Excel转换失败: {e}", file_path)
            raise

    def _convert_xlsx(self, file_path):
        wb = openpyxl.load_workbook(file_path, data_only=True)
        output_files = []

        for sheet_name in wb.sheetnames:
            ws = wb[sheet_name]
            csv_path = self._get_output_path(file_path, sheet_name, self.output_dir)

            data = []
            for row in ws.iter_rows():
                row_data = []
                for cell in row:
                    cell_value = self._process_cell(cell)
                    row_data.append(cell_value)
                data.append(row_data)

            self._write_csv(csv_path, data)
            output_files.append(csv_path)
            self.logger.info(f"工作表已转换: {sheet_name}", file_path)

        return output_files

    def _convert_xls(self, file_path):
        import xlrd

        wb = xlrd.open_workbook(file_path, encoding_override="utf-8")
        output_files = []

        for sheet_idx in range(wb.nsheets):
            sheet = wb.sheet_by_index(sheet_idx)
            sheet_name = sheet.name
            csv_path = self._get_output_path(file_path, sheet_name, self.output_dir)

            data = []
            for row_idx in range(sheet.nrows):
                row_data = []
                for col_idx in range(sheet.ncols):
                    cell_value = sheet.cell_value(row_idx, col_idx)
                    cell_value = self._process_xls_cell(
                        cell_value, sheet, row_idx, col_idx
                    )
                    row_data.append(cell_value)
                data.append(row_data)

            self._write_csv(csv_path, data)
            output_files.append(csv_path)
            self.logger.info(f"工作表已转换: {sheet_name}", file_path)

        return output_files

    def _process_cell(self, cell):
        if cell.value is None:
            return ""

        if isinstance(cell.value, dt.datetime):
            return cell.value.strftime("%Y-%m-%d %H:%M:%S")

        if isinstance(cell.value, (int, float)):
            if self._is_date_format(cell.number_format):
                date_value = dt.datetime(1899, 12, 30) + dt.timedelta(days=cell.value)
                return date_value.strftime("%Y-%m-%d %H:%M:%S")

            if isinstance(cell.value, float):
                if abs(cell.value) >= 1e10 or (
                    abs(cell.value) < 1e-4 and cell.value != 0
                ):
                    return str(Decimal(str(cell.value)).normalize())

            return str(cell.value)

        return str(cell.value)

    def _process_xls_cell(self, cell_value, sheet, row_idx, col_idx):
        if cell_value == "":
            return ""

        if isinstance(cell_value, (int, float)):
            cell_type = sheet.cell_type(row_idx, col_idx)

            if cell_type == xlrd.XL_CELL_DATE:
                date_tuple = xlrd.xldate_as_tuple(cell_value, sheet.book.datemode)
                date_value = dt.datetime(*date_tuple)
                return date_value.strftime("%Y-%m-%d %H:%M:%S")

            if isinstance(cell_value, float):
                if abs(cell_value) >= 1e10 or (
                    abs(cell_value) < 1e-4 and cell_value != 0
                ):
                    return str(Decimal(str(cell_value)).normalize())

            return str(cell_value)

        return str(cell_value)

    def _is_date_format(self, number_format):
        date_formats = [
            "yyyy",
            "yy",
            "mm",
            "dd",
            "hh",
            "ss",
            "y\\-",
            "m\\-",
            "d\\-",
            "年",
            "月",
            "日",
            "时",
            "分",
            "秒",
        ]

        if not number_format:
            return False

        fmt_lower = number_format.lower()
        return any(fmt in fmt_lower for fmt in date_formats)

    def _write_csv(self, file_path, data):
        file_path = get_unique_filename(file_path)
        with open(file_path, "w", encoding="utf-8-sig", newline="") as f:
            writer = csv.writer(f, delimiter=",", lineterminator="\r\n")
            writer.writerows(data)

    def _get_output_path(self, input_path, sheet_name, output_dir=None):
        from utils import sanitize_filename

        base_name = get_base_name(input_path)
        sanitized_sheet_name = sanitize_filename(sheet_name)
        output_name = f"{base_name}[{sanitized_sheet_name}].csv"

        if output_dir:
            return os.path.join(output_dir, output_name)
        else:
            output_dir = os.path.dirname(input_path)
            return os.path.join(output_dir, output_name)
