import chardet


def detect_encoding(file_path):
    with open(file_path, "rb") as f:
        raw_data = f.read(10000)
        result = chardet.detect(raw_data)
        return result["encoding"], result["confidence"]


def read_with_encoding(
    file_path, fallback_encodings=["gbk", "gb2312", "utf-8", "latin-1"]
):
    detected_encoding, confidence = detect_encoding(file_path)

    if confidence > 0.8:
        try:
            with open(file_path, "r", encoding=detected_encoding) as f:
                return f.read()
        except UnicodeDecodeError:
            pass

    for enc in fallback_encodings:
        try:
            with open(file_path, "r", encoding=enc) as f:
                return f.read()
        except UnicodeDecodeError:
            continue

    raise Exception(f"无法解码文件: {file_path}")


def write_csv_with_bom(file_path, data):
    with open(file_path, "w", encoding="utf-8-sig", newline="") as f:
        f.write(data)


def write_markdown_utf8(file_path, content):
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)
