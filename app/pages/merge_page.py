import customtkinter as ctk
from tkinter import messagebox, filedialog

from core.file_dialog import select_excel_files
from services.excel_merger import merge_excel_files

class MergePage(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent)

        self.selected_files = []

        self.build_ui()

    def add_files(self):

        files = select_excel_files()

        if not files:
            return

        self.selected_files = list(files)

        self.files_box.delete("1.0", "end")

        for file in self.selected_files:
            self.files_box.insert("end", file + "\n")


    def clear_files(self):

        self.selected_files.clear()

        self.files_box.delete("1.0", "end")


    def merge_files(self):

        if not self.selected_files:
            messagebox.showwarning(
                "Warning",
                "Please select Excel files."
            )
            return

        output_file = filedialog.asksaveasfilename(
            title="Save merged file",
            defaultextension=".xlsx",
            filetypes=[
                ("Excel Files", "*.xlsx")
            ]
        )

        if not output_file:
            return

        try:

            merge_excel_files(
                self.selected_files,
                output_file
            )

            messagebox.showinfo(
                "Completed",
                "Files merged successfully."
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    def build_ui(self):

        self.grid_columnconfigure(0, weight=1)

        title = ctk.CTkLabel(
            self,
            text="Merge Excel Files",
            font=("Segoe UI", 26, "bold")
        )

        title.grid(
            row=0,
            column=0,
            pady=(30, 15)
        )

        self.files_box = ctk.CTkTextbox(
            self,
            height=240
        )

        self.files_box.grid(
            row=1,
            column=0,
            padx=40,
            sticky="nsew"
        )

        add_btn = ctk.CTkButton(
            self,
            text="Add Files",
            command=self.add_files
        )

        add_btn.grid(
            row=2,
            column=0,
            pady=(20, 10)
        )

        remove_btn = ctk.CTkButton(
            self,
            text="Clear Files",
            command=self.clear_files
        )

        remove_btn.grid(
            row=3,
            column=0,
            pady=10
        )

        merge_btn = ctk.CTkButton(
            self,
            text="Merge",
            width=180,
            height=45,
            command=self.merge_files
        )

        merge_btn.grid(
            row=4,
            column=0,
            pady=30
        )