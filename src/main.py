from excel_splitter import split_excel_workbook
from file_dialog import (
    select_excel_file,
    select_output_folder
)


def main():

    input_file = select_excel_file()

    if not input_file:
        print("No Excel file selected.")
        return

    output_folder = select_output_folder()

    if not output_folder:
        print("No output folder selected.")
        return

    split_excel_workbook(
        input_file,
        output_folder
    )


if __name__ == "__main__":
    main()