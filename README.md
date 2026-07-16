# ExcelSheetSplitter

A Python automation tool that splits an Excel workbook into separate Excel files, one file per worksheet.

## Features

- Select an Excel file using a graphical file picker
- Select an output folder
- Automatically create one Excel file for each worksheet
- Preserve worksheet data
- Simple and easy to use

## Project Structure

```text
ExcelSheetSplitter/
│
├── data/
├── docs/
├── output/
├── src/
│   ├── main.py
│   ├── excel_splitter.py
│   └── file_dialog.py
│
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

## Technologies

- Python
- Pandas
- OpenPyXL
- Tkinter

## Installation

```bash
pip install -r requirements.txt
```

## Run

```bash
python src/main.py
```

## Future Improvements

- Progress Bar
- Modern GUI
- Drag & Drop support
- Export Log
- Executable (.exe)

## Roadmap

### Version 0.1
- Split Excel workbook into separate sheets ✅

### Planned Features

- Split by row count
- Merge Excel files
- Data cleaning
- Export to CSV
- Excel report generation

## Author

Sonya Pira