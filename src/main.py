from ..services.excel_splitter import split_excel_workbook
from ..services.excel_merger import merge_excel_files
from core.file_dialog import select_excel_files, select_output_folder

print("=== Sonya Pira Business Automation ===")
print("1. Split Excel Workbook")
print("2. Merge Excel Files")

choice = input("Choose an option (1/2): ")

if choice == "1":
    split_excel_workbook(
        "data/Online-Store-Orders.xlsx",
        "output"
    )

elif choice == "2":
    while True:
        files = select_excel_files()

        if not files:
            print("No files selected.")
            exit()

        if len(files) >= 2:
            break

    print("Please select at least two Excel files.")

    output_folder = select_output_folder()

    if not output_folder:
        print("No output folder selected.")
        exit()

    output_file = f"{output_folder}/merged.xlsx"

    merge_excel_files(files, output_file)

else:
    print("Invalid option.")