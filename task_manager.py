import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import psutil
import platform
import subprocess

class TaskManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Task Manager")
        self.root.geometry("800x600")

        self.platform = platform.system()
        self.setup_ui()
        self.update_process_list()

    def setup_ui(self):
        columns = ("pid", "name", "status", "memory")
        self.tree = ttk.Treeview(self.root, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col.title())
            self.tree.column(col, anchor="center")
        self.tree.pack(expand=True, fill="both")

        btn_frame = tk.Frame(self.root)
        btn_frame.pack(fill="x", padx=10, pady=5)

        tk.Button(btn_frame, text="Kill Task", command=self.kill_task).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Run New Task", command=self.run_new_task).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Refresh", command=self.update_process_list).pack(side="left", padx=5)

        self.status_bar = tk.Label(self.root, text="Welcome to Task Manager", bd=1, relief="sunken", anchor="w")
        self.status_bar.pack(side="bottom", fill="x")

    def update_process_list(self):
        for i in self.tree.get_children():
            self.tree.delete(i)

        for proc in psutil.process_iter(['pid', 'name', 'status', 'memory_info']):
            try:
                mem_info = proc.info.get('memory_info')
                if mem_info:
                    mem = f"{mem_info.rss // 1024} KB"
                else:
                    mem = "N/A"
                self.tree.insert("", "end", values=(proc.info['pid'], proc.info['name'], proc.info['status'], mem))
            except (psutil.NoSuchProcess, psutil.AccessDenied, AttributeError):
                continue

        self.status_bar.config(text="Process list updated.")

    def kill_task(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a task to kill.")
            return

        pid = self.tree.item(selected[0])['values'][0]
        try:
            p = psutil.Process(pid)
            p.terminate()
            p.wait(timeout=3)
            self.status_bar.config(text=f"Terminated process PID: {pid}")
            self.update_process_list()
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.TimeoutExpired) as e:
            messagebox.showerror("Error", f"Failed to terminate process: {e}")
            self.status_bar.config(text=f"Failed to terminate PID: {pid}")

    def run_new_task(self):
        task = simpledialog.askstring("Run New Task", "Enter the name of the program to run:")
        if task:
            success = self.start_task(task)
            if success is True:
                self.status_bar.config(text=f"Started task: {task}")
                self.update_process_list()
            else:
                messagebox.showerror("Error", f"Failed to run task: {success[1]}")
                self.status_bar.config(text=f"Failed to start task: {task}")

    def start_task(self, task):
        try:
            if self.platform == "Darwin":  # macOS
                subprocess.Popen(["open", "-a", task])
            else:  # Linux or other
                subprocess.Popen([task])
            return True
        except Exception as e:
            return False, str(e)


if __name__ == "__main__":
    root = tk.Tk()
    app = TaskManagerApp(root)
    root.mainloop()
