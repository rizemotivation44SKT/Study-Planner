"""
Study Planner
A beginner-friendly desktop study planner built with Python's Tkinter.
No third-party packages are required.
"""

import json
import tkinter as tk
from datetime import date, datetime
from pathlib import Path
from tkinter import messagebox, ttk

APP_DIR = Path(__file__).resolve().parent
DATA_DIR = APP_DIR / "data"
DATA_FILE = DATA_DIR / "tasks.json"

BG = "#F4F7FB"
CARD = "#FFFFFF"
TEXT = "#172033"
MUTED = "#667085"
PRIMARY = "#4F46E5"
PRIMARY_DARK = "#4338CA"
GREEN = "#15803D"
RED = "#DC2626"
BORDER = "#E4E7EC"


class StudyPlanner:
    def __init__(self, root):
        self.root = root
        self.root.title("Study Planner")
        self.root.geometry("1000x700")
        self.root.minsize(820, 580)
        self.root.configure(bg=BG)

        self.tasks = self.load_tasks()
        self.filter_value = tk.StringVar(value="All")
        self.subject_value = tk.StringVar()
        self.title_value = tk.StringVar()
        self.due_value = tk.StringVar(value=date.today().isoformat())
        self.priority_value = tk.StringVar(value="Medium")

        self.setup_style()
        self.build_interface()
        self.refresh_tasks()

    def setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TCombobox", padding=7, fieldbackground=CARD)
        style.configure(
            "Treeview",
            background=CARD,
            fieldbackground=CARD,
            foreground=TEXT,
            rowheight=38,
            borderwidth=0,
            font=("Segoe UI", 10),
        )
        style.configure(
            "Treeview.Heading",
            background="#EEF2FF",
            foreground=TEXT,
            font=("Segoe UI", 9, "bold"),
            padding=10,
            relief="flat",
        )
        style.map("Treeview", background=[("selected", "#E0E7FF")],
                  foreground=[("selected", TEXT)])
        style.configure("TButton", font=("Segoe UI", 10), padding=(12, 8))

    def load_tasks(self):
        DATA_DIR.mkdir(exist_ok=True)
        if not DATA_FILE.exists():
            return []
        try:
            with DATA_FILE.open("r", encoding="utf-8") as file:
                data = json.load(file)
            return data if isinstance(data, list) else []
        except (json.JSONDecodeError, OSError):
            messagebox.showwarning(
                "Could not load tasks",
                "Your task file could not be read. A new task list will be created."
            )
            return []

    def save_tasks(self):
        DATA_DIR.mkdir(exist_ok=True)
        with DATA_FILE.open("w", encoding="utf-8") as file:
            json.dump(self.tasks, file, indent=4, ensure_ascii=False)

    def build_interface(self):
        # Header
        header = tk.Frame(self.root, bg=PRIMARY, padx=28, pady=22)
        header.pack(fill="x")
        tk.Label(
            header, text="STUDY PLANNER", bg=PRIMARY, fg="#C7D2FE",
            font=("Segoe UI", 9, "bold")
        ).pack(anchor="w")
        tk.Label(
            header, text="Make every study session count.", bg=PRIMARY, fg="white",
            font=("Segoe UI", 23, "bold")
        ).pack(anchor="w", pady=(5, 0))
        tk.Label(
            header, text="Plan your work • Track your progress • Stay consistent",
            bg=PRIMARY, fg="#E0E7FF", font=("Segoe UI", 10)
        ).pack(anchor="w", pady=(4, 0))

        main = tk.Frame(self.root, bg=BG, padx=24, pady=18)
        main.pack(fill="both", expand=True)

        # Summary cards
        summary = tk.Frame(main, bg=BG)
        summary.pack(fill="x", pady=(0, 16))
        self.total_label = self.make_stat_card(summary, "TOTAL TASKS", "0", 0)
        self.pending_label = self.make_stat_card(summary, "PENDING", "0", 1)
        self.done_label = self.make_stat_card(summary, "COMPLETED", "0", 2)

        # Add task card
        form = tk.Frame(main, bg=CARD, highlightbackground=BORDER,
                        highlightthickness=1, padx=16, pady=14)
        form.pack(fill="x", pady=(0, 16))
        tk.Label(form, text="Add a study task", bg=CARD, fg=TEXT,
                 font=("Segoe UI", 12, "bold")).grid(
                     row=0, column=0, columnspan=6, sticky="w", pady=(0, 10)
                 )

        self.add_field(form, "Task", self.title_value, 0, 1, width=28)
        self.add_field(form, "Subject", self.subject_value, 1, 1, width=18)
        self.add_field(form, "Due date (YYYY-MM-DD)", self.due_value, 2, 1, width=15)

        tk.Label(form, text="Priority", bg=CARD, fg=MUTED,
                 font=("Segoe UI", 9, "bold")).grid(row=2, column=4, sticky="w", padx=(10, 4))
        priority = ttk.Combobox(
            form, textvariable=self.priority_value,
            values=["Low", "Medium", "High"], state="readonly", width=10
        )
        priority.grid(row=2, column=5, sticky="ew", padx=(0, 8), pady=3)

        add_button = tk.Button(
            form, text="+ Add task", command=self.add_task,
            bg=PRIMARY, fg="white", activebackground=PRIMARY_DARK,
            activeforeground="white", relief="flat", cursor="hand2",
            font=("Segoe UI", 10, "bold"), padx=18, pady=8
        )
        add_button.grid(row=1, column=6, rowspan=2, padx=(12, 0), sticky="e")

        # Task list section
        list_card = tk.Frame(main, bg=CARD, highlightbackground=BORDER,
                             highlightthickness=1, padx=14, pady=12)
        list_card.pack(fill="both", expand=True)

        toolbar = tk.Frame(list_card, bg=CARD)
        toolbar.pack(fill="x", pady=(0, 10))
        tk.Label(toolbar, text="Your study tasks", bg=CARD, fg=TEXT,
                 font=("Segoe UI", 12, "bold")).pack(side="left")
        tk.Label(toolbar, text="Show:", bg=CARD, fg=MUTED,
                 font=("Segoe UI", 9)).pack(side="right", padx=(8, 4))
        filter_box = ttk.Combobox(
            toolbar, textvariable=self.filter_value,
            values=["All", "Pending", "Completed"], state="readonly", width=12
        )
        filter_box.pack(side="right")
        filter_box.bind("<<ComboboxSelected>>", lambda _event: self.refresh_tasks())

        columns = ("task", "subject", "due", "priority", "status")
        self.table = ttk.Treeview(list_card, columns=columns, show="headings")
        headings = {
            "task": ("TASK", 300),
            "subject": ("SUBJECT", 150),
            "due": ("DUE DATE", 130),
            "priority": ("PRIORITY", 100),
            "status": ("STATUS", 120),
        }
        for key, (label, width) in headings.items():
            self.table.heading(key, text=label)
            self.table.column(key, width=width, minwidth=70, anchor="w")
        self.table.pack(fill="both", expand=True)

        self.table.tag_configure("completed", foreground="#98A2B3")
        self.table.tag_configure("overdue", foreground=RED)

        actions = tk.Frame(list_card, bg=CARD)
        actions.pack(fill="x", pady=(12, 0))
        tk.Button(
            actions, text="Mark complete / pending", command=self.toggle_task,
            bg="#EEF2FF", fg=PRIMARY, activebackground="#E0E7FF",
            relief="flat", cursor="hand2", font=("Segoe UI", 9, "bold"),
            padx=12, pady=8
        ).pack(side="left")
        tk.Button(
            actions, text="Delete selected", command=self.delete_task,
            bg="#FEF2F2", fg=RED, activebackground="#FEE2E2",
            relief="flat", cursor="hand2", font=("Segoe UI", 9, "bold"),
            padx=12, pady=8
        ).pack(side="left", padx=8)

        self.status_label = tk.Label(
            main, text="Your tasks are saved automatically on this device.",
            bg=BG, fg=MUTED, font=("Segoe UI", 9)
        )
        self.status_label.pack(anchor="w", pady=(8, 0))

    def make_stat_card(self, parent, title, value, column):
        card = tk.Frame(parent, bg=CARD, highlightbackground=BORDER,
                        highlightthickness=1, padx=16, pady=12)
        card.grid(row=0, column=column, sticky="ew", padx=(0 if column == 0 else 10, 0))
        parent.grid_columnconfigure(column, weight=1)
        tk.Label(card, text=title, bg=CARD, fg=MUTED,
                 font=("Segoe UI", 8, "bold")).pack(anchor="w")
        number = tk.Label(card, text=value, bg=CARD, fg=TEXT,
                          font=("Segoe UI", 21, "bold"))
        number.pack(anchor="w", pady=(3, 0))
        return number

    @staticmethod
    def add_field(parent, label, variable, column, row, width=18):
        tk.Label(parent, text=label, bg=CARD, fg=MUTED,
                 font=("Segoe UI", 9, "bold")).grid(
                     row=row, column=column * 2, sticky="w", padx=(0, 5)
                 )
        entry = tk.Entry(
            parent, textvariable=variable, width=width,
            relief="solid", bd=1, bg="#FFFFFF", fg=TEXT,
            font=("Segoe UI", 10), highlightthickness=0
        )
        entry.grid(row=row, column=column * 2 + 1, sticky="ew", padx=(0, 10), pady=3, ipady=5)

    def add_task(self):
        title = self.title_value.get().strip()
        subject = self.subject_value.get().strip()
        due = self.due_value.get().strip()

        if not title:
            messagebox.showerror("Missing task", "Please enter a task title.")
            return
        if not subject:
            messagebox.showerror("Missing subject", "Please enter a subject.")
            return
        try:
            datetime.strptime(due, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror(
                "Invalid date", "Enter the due date in YYYY-MM-DD format, for example 2026-12-31."
            )
            return

        task = {
            "id": str(int(datetime.now().timestamp() * 1000000)),
            "title": title,
            "subject": subject,
            "due_date": due,
            "priority": self.priority_value.get(),
            "completed": False,
        }
        self.tasks.append(task)
        self.save_tasks()
        self.title_value.set("")
        self.subject_value.set("")
        self.due_value.set(date.today().isoformat())
        self.priority_value.set("Medium")
        self.refresh_tasks()
        self.status_label.config(text="Task added and saved.")

    def selected_task(self):
        selection = self.table.selection()
        if not selection:
            messagebox.showinfo("Select a task", "Please select a task from the list first.")
            return None
        task_id = selection[0]
        return next((task for task in self.tasks if task["id"] == task_id), None)

    def toggle_task(self):
        task = self.selected_task()
        if task is None:
            return
        task["completed"] = not task.get("completed", False)
        self.save_tasks()
        self.refresh_tasks()
        self.status_label.config(text="Task status updated.")

    def delete_task(self):
        task = self.selected_task()
        if task is None:
            return
        if messagebox.askyesno("Delete task", f'Delete "{task["title"]}"?'):
            self.tasks = [item for item in self.tasks if item["id"] != task["id"]]
            self.save_tasks()
            self.refresh_tasks()
            self.status_label.config(text="Task deleted.")

    def refresh_tasks(self):
        for item in self.table.get_children():
            self.table.delete(item)

        filter_choice = self.filter_value.get()
        visible_tasks = []
        for task in self.tasks:
            completed = task.get("completed", False)
            if filter_choice == "Pending" and completed:
                continue
            if filter_choice == "Completed" and not completed:
                continue
            visible_tasks.append(task)

        for task in sorted(visible_tasks, key=lambda item: item.get("due_date", "")):
            completed = task.get("completed", False)
            status = "Completed" if completed else "Pending"
            tag = "completed" if completed else ""
            if not completed and task.get("due_date", "") < date.today().isoformat():
                tag = "overdue"
            self.table.insert(
                "", "end", iid=task["id"],
                values=(
                    task.get("title", ""),
                    task.get("subject", ""),
                    task.get("due_date", ""),
                    task.get("priority", "Medium"),
                    status,
                ),
                tags=(tag,) if tag else ()
            )

        total = len(self.tasks)
        done = sum(1 for task in self.tasks if task.get("completed", False))
        self.total_label.config(text=str(total))
        self.pending_label.config(text=str(total - done))
        self.done_label.config(text=str(done))


def main():
    root = tk.Tk()
    StudyPlanner(root)
    root.mainloop()


if __name__ == "__main__":
    main()
