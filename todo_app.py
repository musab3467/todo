import tkinter as tk
from tkinter import ttk, messagebox

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart To-Do List")
        self.root.geometry("500x500")
        self.root.resizable(False, False)
        
        self.tasks = []
        self.priority_colors = {"Low": "#90EE90", "Medium": "#FFA500", "High": "#FF6B6B"}
        
        # Setup UI
        self.setup_ui()
    
    def setup_ui(self):
        # Title
        title = tk.Label(self.root, text="My Tasks", font=("Arial", 16, "bold"))
        title.pack(pady=10)
        
        # Input frame
        input_frame = tk.Frame(self.root)
        input_frame.pack(pady=10, padx=10, fill=tk.X)
        
        tk.Label(input_frame, text="Task:", font=("Arial", 10)).pack(side=tk.LEFT, padx=5)
        self.task_input = tk.Entry(input_frame, font=("Arial", 10), width=25)
        self.task_input.pack(side=tk.LEFT, padx=5)
        self.task_input.bind("<Return>", lambda e: self.add_task())
        
        tk.Label(input_frame, text="Priority:", font=("Arial", 10)).pack(side=tk.LEFT, padx=5)
        self.priority_var = tk.StringVar(value="Medium")
        priority_combo = ttk.Combobox(
            input_frame, 
            textvariable=self.priority_var, 
            values=["Low", "Medium", "High"],
            state="readonly",
            width=8
        )
        priority_combo.pack(side=tk.LEFT, padx=5)
        
        # Button frame
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)
        
        add_btn = tk.Button(
            button_frame, 
            text="Add Task", 
            command=self.add_task,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=15
        )
        add_btn.pack(side=tk.LEFT, padx=5)
        
        del_btn = tk.Button(
            button_frame, 
            text="Delete Task", 
            command=self.delete_task,
            bg="#f44336",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=15
        )
        del_btn.pack(side=tk.LEFT, padx=5)
        
        # Task listbox
        tk.Label(self.root, text="Tasks:", font=("Arial", 10)).pack(anchor=tk.W, padx=10, pady=(5, 0))
        
        self.listbox = tk.Listbox(
            self.root, 
            font=("Arial", 10),
            height=15,
            width=60,
            selectmode=tk.SINGLE
        )
        self.listbox.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)
    
    def add_task(self):
        task_name = self.task_input.get().strip()
        if not task_name:
            messagebox.showwarning("Empty Task", "Please enter a task name!")
            return
        
        priority = self.priority_var.get()
        task = {"name": task_name, "priority": priority}
        self.tasks.append(task)
        
        self.task_input.delete(0, tk.END)
        self.update_listbox()
        self.task_input.focus()
    
    def delete_task(self):
        try:
            selected_index = self.listbox.curselection()[0]
            self.tasks.pop(selected_index)
            self.update_listbox()
        except IndexError:
            messagebox.showwarning("No Selection", "Please select a task to delete!")
    
    def update_listbox(self):
        self.listbox.delete(0, tk.END)
        for task in self.tasks:
            text = f"{task['name']} [{task['priority']}]"
            self.listbox.insert(tk.END, text)
            color = self.priority_colors[task['priority']]
            index = self.listbox.index(tk.END) - 1
            self.listbox.itemconfig(index, bg=color)

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()
