from tkinter import Tk, filedialog


def select_excel_file():
    root = Tk()
    root.withdraw()

    return filedialog.askopenfilename(
        title="Select Excel File",
        filetypes=[("Excel Files", "*.xlsx *.xls")]
    )


def select_output_folder():
    root = Tk()
    root.withdraw()

    return filedialog.askdirectory(
        title="Select Output Folder"
    )