# File Converter

A convenient file conversion tool that runs directly on all Windows systems.

## Features

### Excel → CSV Conversion
- Convert `.xlsx` and `.xls` files to CSV format
- Automatically process all worksheets, generating separate CSV files
- Correctly handle date formats without losing formatting
- Preserve calculated values (not formulas)
- Prevent scientific notation display for numbers
- UTF-8-BOM encoding to ensure proper Chinese character display

### Word → Markdown Conversion
- Convert `.doc` and `.docx` files to Markdown format
- Automatically detect encoding for legacy `.doc` files
- Extract images and save them to folders named after the file
- Preserve table structure, heading hierarchy, list formatting
- UTF-8 encoding

## System Requirements

- Operating System: Windows 10/11
- Legacy `.doc` file conversion requires Microsoft Word to be installed
- Recommended RAM: 4GB or more

## Usage

### Using the Executable
1. Drag and drop files onto the program icon to start conversion
2. Supports batch conversion with multiple files
3. Conversion progress is displayed in a window
4. Converted files are generated in the same directory as the original files
5. Error logs are saved in the `log` folder in the program directory

### Running from Source
```bash
# Install dependencies
pip install -r requirements.txt

# Run the program
python main.py [file_path]
```

## Output File Naming

- **Excel to CSV**: `filename[worksheet_name].csv`
  - Example: `data[Sheet1].csv`
- **Word to Markdown**: `filename.md`
- **Word Images**: `filename/image_1.png`, `filename/image_2.png`, etc.

## Notes

- Legacy `.doc` files require Microsoft Word to be installed on the system
- If the output file already exists, a number will be automatically appended (e.g., `file_2.csv`)
- Special characters (emoji, mathematical symbols, etc.) are fully preserved
- Converted files are saved in the `files_converted` folder in the same directory as the original files

## Error Handling

- Each file conversion failure doesn't affect other files
- Failed files can be retried
- Complete error information is recorded in log files
- The conversion window displays the status of all files

## Encoding Support

- **CSV Files**: UTF-8 with BOM
- **Markdown Files**: UTF-8
- **Auto-detection**: Legacy `.doc` file encoding (GB2312/GBK/UTF-8, etc.)

## Dependencies

- `openpyxl==3.1.2` - Excel file processing
- `xlrd==2.0.1` - Legacy Excel file processing
- `python-docx==0.8.11` - Word file processing
- `pywin32==306` - Windows system integration
- `chardet==5.2.0` - Encoding detection

## Build Instructions

For detailed build instructions, please see [BUILD.md](BUILD.md)

## License

[TBD]

## Author

[TBD]

## Contributing

Issues and pull requests are welcome!

## Changelog

### Version 1.0.0
- Initial release
- Excel to CSV conversion support
- Word to Markdown conversion support
- Progress display and error handling

## License

MIT License