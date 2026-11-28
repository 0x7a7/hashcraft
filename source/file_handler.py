
import os
import stat
import tkinter as tk

from tkinter import filedialog
from source.engine import HashEngine


class FileHandler:

    @staticmethod
    def select_file():

        print("\nPress ENTER to upload a file...")
        input()

        root = tk.Tk()
        root.withdraw()

        try:
            root.attributes("-topmost", True)

            file_path = filedialog.askopenfilename(
                title="Hash Craft - Select a File",
                filetypes=[
                    ("All Files", "*.*")
                ]
            )

        finally:
            root.destroy()

        if not file_path:
            print("\nFile selection cancelled.")
            return None

        return file_path

    @staticmethod
    def process_file():

        file_path = FileHandler.select_file()

        if not file_path:
            return None

        if os.path.islink(file_path):
            raise ValueError("Symbolic links are not accepted.")

        if not os.path.exists(file_path):
            raise FileNotFoundError("File does not exist.")

        if not os.path.isfile(file_path):
            raise ValueError("Only regular files are accepted.")

        # Open file strictly in binary read-only mode.
        with open(file_path, "rb") as file:

            file_stat = os.fstat(file.fileno())

            if not stat.S_ISREG(file_stat.st_mode):
                raise ValueError("Not a regular file.")

            print("\nFile selected successfully!")
            print("File name:", os.path.basename(file_path))
            print("Generating hashes...\n")

            results = HashEngine.generate_hashes(file)

        # File is automatically closed.
        # No temporary upload copy is created.

        return results
