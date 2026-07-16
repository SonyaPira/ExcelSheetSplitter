import customtkinter as ctk
from tkinter import messagebox

from core.file_dialog import (
    select_excel_file,
    select_output_folder,
)

from services.excel_splitter import split_excel_workbook
from app.pages.merge_page import MergePage

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")


class MainWindow(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Sonya Pira Business Automation")
        self.geometry("900x580")
        self.minsize(850, 550)

        self.build_ui()

    def split_workbook(self):

        excel_file = select_excel_file()

        if not excel_file:
            return

        output_folder = select_output_folder()

        if not output_folder:
            return

        split_excel_workbook(
            excel_file,
            output_folder
        )

        messagebox.showinfo(
            "Completed",
            "Workbook split successfully."
        )


    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()


    def show_home(self):

        self.clear_content()

        center = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )

        center.pack(expand=True)

        title = ctk.CTkLabel(
            center,
            text="Business Automation",
            font=("Segoe UI", 28, "bold")
        )

        title.pack(pady=(0, 10))

        subtitle = ctk.CTkLabel(
            center,
            text="Choose a tool from the left panel",
            font=("Segoe UI", 16)
        )

        subtitle.pack()

        exit_btn = ctk.CTkButton(
            self.content,
            text="Exit",
            width=120,
            command=self.destroy
        )

        exit_btn.pack(
            side="bottom",
            anchor="e",
            padx=30,
            pady=30
        )


    def show_merge_page(self):

        self.clear_content()

        page = MergePage(self.content)

        page.pack(
            fill="both",
            expand=True
        )
    

    def build_ui(self):

        # ================= Layout =================

        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # ================= Sidebar =================

        sidebar = ctk.CTkFrame(
            self,
            width=240,
            corner_radius=0
        )

        sidebar.grid(
            row=0,
            column=0,
            sticky="ns"
        )

        sidebar.grid_propagate(False)

        sidebar.grid_rowconfigure(0, weight=0)
        sidebar.grid_rowconfigure(1, weight=0)
        sidebar.grid_rowconfigure(2, weight=1)

        split_btn = ctk.CTkButton(
            sidebar,
            text="📄 Split Workbook",
            width=180,
            height=48,
            font=("Segoe UI", 15, "bold"),
            command=self.split_workbook
        )

        split_btn.grid(
            row=0,
            column=0,
            padx=20,
            pady=(50, 15),
            sticky="ew"
        )

        merge_btn = ctk.CTkButton(
            sidebar,
            text="🔗 Merge Files",
            width=180,
            height=48,
            font=("Segoe UI", 15, "bold"),
            command=self.show_merge_page
        )

        merge_btn.grid(
            row=1,
            column=0,
            padx=20,
            sticky="ew"
        )

        # ================= Main =================

        self.content = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.content.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        self.content.grid_columnconfigure(0, weight=1)
        self.content.grid_rowconfigure(0, weight=1)
        self.content.grid_rowconfigure(1, weight=0)
        
        self.show_home()

