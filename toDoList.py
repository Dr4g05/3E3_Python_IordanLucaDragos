
import tkinter as tk
from tkinter import messagebox
import json
import os


class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To Do List")
        self.root.geometry("500x700")
        self.root.resizable(False, False)

        self.tasks = []
        self.current_filter = "All"


        self.load_tasks()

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


        filter_frame = tk.Frame(root)
        filter_frame.pack(pady=10)

        tk.Label(
            filter_frame,
            text="Filter:",
            font=("Arial", 11, "bold")
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            filter_frame,
            text="All",
            command=lambda: self.set_filter("All"),
            width=8
        ).pack(side=tk.LEFT, padx=3)

        tk.Button(
            filter_frame,
            text="Unfinished",
            command=lambda: self.set_filter("Unfinished"),
            width=8
        ).pack(side=tk.LEFT, padx=3)

        tk.Button(
            filter_frame,
            text="Finished",
            command=lambda: self.set_filter("Finished"),
            width=10
        ).pack(side=tk.LEFT, padx=3)

  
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


        complete_button = tk.Button(
            root,
            text="Mark as Finished / Unfinished",
            command=self.toggle_task,
            width=30,
            bg="#2196F3",
            fg="white"
        )
        complete_button.pack(pady=5)


        delete_button = tk.Button(
            root,
            text="Delete Selected Task",
            command=self.delete_task,
            width=25,
            bg="#f44336",
            fg="white"
        )
        delete_button.pack(pady=5)


        sort_button = tk.Button(
            root,
            text="Sort: Unfinished First",
            command=self.sort_tasks,
            width=25
        )
        sort_button.pack(pady=5)


        self.status_label = tk.Label(
            root,
            text="Total tasks: 0",
            font=("Arial", 10)
        )
        self.status_label.pack(pady=10)


        self.root.protocol("WM_DELETE_WINDOW", self.close_app)

        self.refresh_list()

    def add_task(self, event=None):
        task = self.task_entry.get().strip()

        if not task:
            messagebox.showwarning(
                "Invalid Task",
                "Please enter a task before adding."
            )
            return

        self.tasks.append({
            "name": task,
            "completed": False
        })

        self.task_entry.delete(0, tk.END)

        self.save_tasks()
        self.refresh_list()
        self.task_entry.focus()

    def delete_task(self):
        selection = self.task_listbox.curselection()

        if not selection:
            messagebox.showwarning(
                "No Selection",
                "Please select a task to delete."
            )
            return

        visible_tasks = self.get_visible_tasks()
        index = visible_tasks[selection[0]]

        deleted_task = self.tasks.pop(index)

        self.save_tasks()
        self.refresh_list()

        messagebox.showinfo(
            "Task Deleted",
            f'Task "{deleted_task["name"]}" was deleted.'
        )

    def toggle_task(self):
        selection = self.task_listbox.curselection()

        if not selection:
            messagebox.showwarning(
                "No Selection",
                "Please select a task first."
            )
            return

        visible_tasks = self.get_visible_tasks()
        index = visible_tasks[selection[0]]

        self.tasks[index]["completed"] = not self.tasks[index]["completed"]

        self.save_tasks()
        self.refresh_list()

    def set_filter(self, filter_name):
        self.current_filter = filter_name
        self.refresh_list()

    def get_visible_tasks(self):
        visible_tasks = []

        for index, task in enumerate(self.tasks):

            if self.current_filter == "All":
                visible_tasks.append(index)

            elif self.current_filter == "Unfinished":
                if not task["completed"]:
                    visible_tasks.append(index)

            elif self.current_filter == "Finished":
                if task["completed"]:
                    visible_tasks.append(index)

        return visible_tasks

    def sort_tasks(self):
        self.tasks.sort(
            key=lambda task: task["completed"]
        )

        self.save_tasks()
        self.refresh_list()

    def refresh_list(self):
        self.task_listbox.delete(0, tk.END)

        visible_tasks = self.get_visible_tasks()

        for number, index in enumerate(visible_tasks, start=1):
            task = self.tasks[index]

            if task["completed"]:
                task_text = f"{number}. [FINISHED] {task['name']}"
            else:
                task_text = f"{number}. [UNFINISHED] {task['name']}"

            self.task_listbox.insert(tk.END, task_text)

        total_tasks = len(self.tasks)

        finished_tasks = sum(
            1 for task in self.tasks if task["completed"]
        )

        unfinished_tasks = total_tasks - finished_tasks

        self.status_label.config(
            text=(
                f"Total: {total_tasks} | "
                f"Unfinished: {unfinished_tasks} | "
                f"Finished: {finished_tasks}"
            )
        )

    def save_tasks(self):
        try:
            with open("tasks.json", "w", encoding="utf-8") as file:
                json.dump(
                    self.tasks,
                    file,
                    indent=4
                )

        except OSError as error:
            messagebox.showerror(
                "Save Error",
                f"Could not save tasks: {error}"
            )

    def load_tasks(self):
        if not os.path.exists("tasks.json"):
            self.tasks = []
            return

        try:
            with open("tasks.json", "r", encoding="utf-8") as file:
                self.tasks = json.load(file)

            if not isinstance(self.tasks, list):
                raise ValueError("Invalid tasks file.")

            self.tasks = [
                task for task in self.tasks
                if isinstance(task, dict)
                and isinstance(task.get("name"), str)
                and isinstance(task.get("completed"), bool)
            ]

        except (json.JSONDecodeError, OSError, ValueError) as error:
            self.tasks = []

            messagebox.showwarning(
                "Loading Error",
                f"Could not load tasks: {error}"
            )

    def close_app(self):
        self.save_tasks()
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()
