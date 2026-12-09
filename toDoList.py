
import tkinter as tk
from tkinter import messagebox


class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To Do List")
        self.root.geometry("500x650")
        self.root.resizable(False, False)

        self.tasks = []

        title = tk.Label(
            root,
            text="My To Do List",
            font=("Arial", 22, "bold")
        )
        title.pack(pady=20)


        input_frame = tk.Frame(root)
        input_frame.pack(pady=10)

        self.task_entry = tk.Entry(
            input_frame,
            width=30,
            font=("Arial", 12)
        )
        self.task_entry.pack(side=tk.LEFT, padx=5)
        self.task_entry.bind("<Return>", self.add_task)

        add_button = tk.Button(
            input_frame,
            text="Add Task",
            command=self.add_task,
            width=10,
            bg="#4CAF50",
            fg="white"
        )
        add_button.pack(side=tk.LEFT)


        list_label = tk.Label(
            root,
            text="Your Tasks:",
            font=("Arial", 13, "bold")
        )
        list_label.pack(pady=10)

        self.task_listbox = tk.Listbox(
            root,
            width=45,
            height=15,
            font=("Arial", 12),
            selectmode=tk.SINGLE
        )
        self.task_listbox.pack(pady=5)


        delete_button = tk.Button(
            root,
            text="Delete Selected Task",
            command=self.delete_task,
            width=25,
            bg="#f44336",
            fg="white"
        )
        delete_button.pack(pady=15)


        self.status_label = tk.Label(
            root,
            text="Total tasks: 0",
            font=("Arial", 10)
        )
        self.status_label.pack(pady=5)

    def add_task(self, event=None):
        task = self.task_entry.get().strip()

        if not task:
            messagebox.showwarning(
                "Invalid Task",
                "Please enter a task before adding."
            )
            return

        self.tasks.append(task)
        self.refresh_list()

        self.task_entry.delete(0, tk.END)
        self.task_entry.focus()

    def delete_task(self):
        selection = self.task_listbox.curselection()

        if not selection:
            messagebox.showwarning(
                "No Selection",
                "Please select a task to delete."
            )
            return

        index = selection[0]
        deleted_task = self.tasks.pop(index)

        self.refresh_list()

        self.status_label.config(
            text=f'Deleted: "{deleted_task}"'
        )

    def refresh_list(self):
        self.task_listbox.delete(0, tk.END)

        for index, task in enumerate(self.tasks, start=1):
            self.task_listbox.insert(
                tk.END,
                f"{index}. {task}"
            )

        self.status_label.config(
            text=f"Total tasks: {len(self.tasks)}"
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()
