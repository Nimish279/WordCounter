import tkinter as tk
from tkinter import filedialog, messagebox
from collections import Counter
import re
from database import Database

class WordCounterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("DSA Project: Word Frequency (HashMap + MySQL)")
        self.root.geometry("480x560")

        self.db = Database()
        self.file_path = None

        tk.Label(
            root,
            text="Word Frequency Counter",
            font=("Arial", 16, "bold")
        ).pack(pady=10)

        tk.Button(
            root,
            text="Select Text File",
            command=self.select_file
        ).pack()

        self.file_label = tk.Label(
            root,
            text="No file selected",
            fg="blue"
        )
        self.file_label.pack(pady=5)

        tk.Button(
            root,
            text="Process & Save to DB",
            command=self.process_file
        ).pack(pady=5)

        tk.Label(
            root,
            text="Unique Words in Database:"
        ).pack(pady=10)

        self.result_text = tk.Text(root, height=15, width=50)
        self.result_text.pack()

        tk.Button(
            root,
            text="Clear All Data",
            fg="red",
            command=self.clear_all
        ).pack(pady=10)

        self.display_db_results()

    def select_file(self):
        self.file_path = filedialog.askopenfilename(
            filetypes=[("Text Files", "*.txt")]
        )
        if self.file_path:
            self.file_label.config(
                text=f"Selected: {self.file_path.split('/')[-1]}"
            )

    def process_file(self):
        if not self.file_path:
            messagebox.showwarning("Warning", "Please select a file first.")
            return

        with open(self.file_path, "r", encoding="utf-8") as file:
            text = file.read().lower()

        words = re.findall(r"\b[a-z]+\b", text)
        word_count = Counter(words)

        self.db.insert_word_counts(word_count)
        self.display_db_results()

    def display_db_results(self):
        self.result_text.delete("1.0", tk.END)

        results = self.db.get_results_from_db()
        if not results:
            self.result_text.insert(tk.END, "No data available.\n")
            return

        self.result_text.insert(
            tk.END,
            f"Total Unique Words: {len(results)}\n"
        )
        self.result_text.insert(tk.END, "-" * 35 + "\n")

        for word, freq in results:
            self.result_text.insert(
                tk.END,
                f"{word}: {freq}\n"
            )

    def clear_all(self):
        confirm = messagebox.askyesno(
            "Confirm",
            "Are you sure you want to delete all data?"
        )
        if confirm:
            self.db.clear_all_data()
            self.display_db_results()

if __name__ == "__main__":
    root = tk.Tk()
    app = WordCounterApp(root)
    root.mainloop()
