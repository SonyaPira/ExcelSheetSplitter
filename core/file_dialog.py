from tkinter import Tk, filedialog


def select_excel_file():
    root = Tk()
    root.withdraw()

    file = filedialog.askopenfilename(
        title="Select Excel File",
        filetypes=[("Excel Files", "*.xlsx *.xls")]
    )

    root.destroy()
    return file


def select_output_folder():
    root = Tk()
    root.withdraw()

    folder = filedialog.askdirectory(
        title="Select Output Folder"
    )

    root.destroy()
    return folder


def select_excel_files():
    root = Tk()
    root.withdraw()

    files = filedialog.askopenfilenames(
        title="Select Excel Files",
        filetypes=[("Excel Files", "*.xlsx *.xls")]
    )

    root.destroy()
    return files