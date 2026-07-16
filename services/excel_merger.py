import pandas as pd


def merge_excel_files(file_paths, output_file: str) -> None:
    all_data = []

    for file_path in file_paths:
        df = pd.read_excel(file_path)
        all_data.append(df)

    if not all_data:
        print("No Excel files selected.")
        return

    merged_df = pd.concat(all_data, ignore_index=True)
    merged_df.to_excel(output_file, index=False)

    print(f"Merged file saved to: {output_file}")