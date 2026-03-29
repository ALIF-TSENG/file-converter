import os
from docx.api import Document
from docx.oxml.ns import qn
from utils import (
    get_unique_filename,
    get_base_name,
    ensure_dir_exists,
    sanitize_filename,
)
from encoding_handler import write_markdown_utf8
from logger import Logger


class WordConverter:
    def __init__(self, logger=None, output_dir=None):
        self.logger = logger or Logger()
        self.output_dir = output_dir

    def convert(self, file_path):
        try:
            ext = os.path.splitext(file_path)[1].lower()

            if ext == ".docx":
                return self._convert_docx(file_path)
            elif ext == ".doc":
                return self._convert_doc(file_path)
            else:
                raise ValueError(f"不支持的Word文件格式: {ext}")

        except Exception as e:
            self.logger.error(f"Word转换失败: {e}", file_path)
            raise

    def _convert_docx(self, file_path):
        doc = Document(file_path)
        base_name = get_base_name(file_path)

        if self.output_dir:
            output_path = os.path.join(self.output_dir, f"{base_name}.md")
            images_dir = os.path.join(self.output_dir, base_name)
        else:
            output_path = os.path.join(os.path.dirname(file_path), f"{base_name}.md")
            images_dir = os.path.join(os.path.dirname(file_path), base_name)

        output_path = get_unique_filename(output_path)
        ensure_dir_exists(images_dir)

        markdown_content = self._process_docx_content(doc, images_dir, base_name)

        write_markdown_utf8(output_path, markdown_content)
        self.logger.info(f"Docx已转换", file_path)

        return output_path

    def _convert_doc(self, file_path):
        try:
            import win32com.client
            import tempfile
            import shutil
        except ImportError:
            raise Exception("转换旧格式doc文件需要安装pywin32库")

        word = win32com.client.Dispatch("Word.Application")
        word.Visible = False

        try:
            if not os.path.exists(file_path):
                raise FileNotFoundError(f"文件不存在: {file_path}")

            abs_path = os.path.abspath(file_path)

            base_name = get_base_name(file_path)

            if self.output_dir:
                output_path = os.path.join(self.output_dir, f"{base_name}.md")
                images_dir = os.path.join(self.output_dir, base_name)
            else:
                output_path = os.path.join(
                    os.path.dirname(file_path), f"{base_name}.md"
                )
                images_dir = os.path.join(os.path.dirname(file_path), base_name)

            output_path = get_unique_filename(output_path)
            ensure_dir_exists(images_dir)

            temp_dir = tempfile.mkdtemp()
            temp_file_name = "temp_convert.doc"
            temp_file_path = os.path.join(temp_dir, temp_file_name)

            shutil.copy2(abs_path, temp_file_path)

            doc = word.Documents.Open(
                temp_file_path,
                ConfirmConversions=False,
                ReadOnly=False,
                AddToRecentFiles=False,
            )

            temp_docx = os.path.join(temp_dir, "temp_convert.docx")
            doc.SaveAs2(temp_docx, FileFormat=16)
            doc.Close()

            docx_doc = Document(temp_docx)
            markdown_content = self._process_docx_content(
                docx_doc, images_dir, base_name
            )

            write_markdown_utf8(output_path, markdown_content)
            self.logger.info(f"Docx已转换", file_path)

            try:
                os.remove(temp_docx)
            except:
                pass

            try:
                os.remove(temp_file_path)
            except:
                pass

            try:
                os.rmdir(temp_dir)
            except:
                pass

            return output_path

        except Exception as e:
            self.logger.error(f"Doc转换失败: {e}", file_path)
            raise
        finally:
            word.Quit()

    def _process_docx_content(self, doc, images_dir, base_name):
        markdown_lines = []
        in_table = False
        current_table = []

        for para in doc.paragraphs:
            if para.style.name.startswith("Heading"):
                level = int(para.style.name.replace("Heading ", ""))
                markdown_lines.append(f"{'#' * level} {para.text}\n")
            else:
                markdown_lines.append(f"{para.text}\n")

        for table in doc.tables:
            markdown_lines.append("\n")
            markdown_lines.append(self._table_to_markdown(table))
            markdown_lines.append("\n")

        for rel in doc.part.rels.values():
            if "image" in rel.target_ref:
                try:
                    image_part = rel.target_part
                    image_data = image_part.blob
                    image_ext = rel.target_ref.split(".")[-1]
                    image_name = f"image_{len(os.listdir(images_dir)) + 1}.{image_ext}"
                    image_path = os.path.join(images_dir, image_name)

                    with open(image_path, "wb") as img_file:
                        img_file.write(image_data)

                    image_relative_path = f"{base_name}/{image_name}"
                    markdown_lines.append(f"\n![图片]({image_relative_path})\n")
                except Exception as e:
                    self.logger.warning(f"图片提取失败: {e}")

        return "\n".join(markdown_lines)

    def _table_to_markdown(self, table):
        markdown_lines = []

        for i, row in enumerate(table.rows):
            cells = [cell.text.replace("\n", " ").strip() for cell in row.cells]
            markdown_line = "| " + " | ".join(cells) + " |"
            markdown_lines.append(markdown_line)

            if i == 0:
                separator = "| " + " | ".join(["---"] * len(cells)) + " |"
                markdown_lines.append(separator)

        return "\n".join(markdown_lines)
