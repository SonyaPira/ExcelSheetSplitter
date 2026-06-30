import os
import pandas as pd


def split_excel_workbook(file_path, output_folder):
    workbook = pd.ExcelFile(file_path)

    print("Processing workbook...\n")

    for sheet_name in workbook.sheet_names:

        dataframe = pd.read_excel(
            workbook,
            sheet_name=sheet_name
        )

        output_file = os.path.join(
            output_folder,
            f"{sheet_name}.xlsx"
        )

        dataframe.to_excel(
            output_file,
            index=False
        )

        print(f"✔ Saved: {sheet_name}")

    print("\nFinished Successfully.")