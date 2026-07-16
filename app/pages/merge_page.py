import customtkinter as ctk


class MergePage(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent)

        self.selected_files = []

        self.build_ui()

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
            text="Add Files"
        )

        add_btn.grid(
            row=2,
            column=0,
            pady=(20, 10)
        )

        remove_btn = ctk.CTkButton(
            self,
            text="Remove Selected"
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
            height=45
        )

        merge_btn.grid(
            row=4,
            column=0,
            pady=30
        )