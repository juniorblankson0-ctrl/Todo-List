import tkinter as tk
from tkinter import simpledialog, messagebox

tasks = []

def add_task():
    task = simpledialog.askstring("Add Task", "Enter task to be added:")
    if task:
        tasks.append(task)
        update_listbox()
        messagebox.showinfo("Success", "Task added successfully.")

def view_tasks():
    if tasks:
        update_listbox()
    else:
        messagebox.showinfo("Info", "No tasks added.")

def edit_task():
    try:
        selected = listbox.curselection()[0]
        new_task = simpledialog.askstring("Edit Task", "Edit the selected task:", initialvalue=tasks[selected])
        if new_task:
            tasks[selected] = new_task
            update_listbox()
            messagebox.showinfo("Success", "Task edited successfully.")
    except IndexError:
        messagebox.showwarning("Warning", "Please select a task to edit.")

def delete_task():
    try:
        selected = listbox.curselection()[0]
        del tasks[selected]
        update_listbox()
        messagebox.showinfo("Success", "Task deleted successfully.")
    except IndexError:
        messagebox.showwarning("Warning", "Please select a task to delete.")

def update_listbox():
    listbox.delete(0, tk.END)
    for i, task in enumerate(tasks):
        listbox.insert(tk.END, f"{i+1}. {task}")

def exit_app():
    root.destroy()

# --- GUI SETUP ---
root = tk.Tk()
root.title("To-Do List App")
root.geometry("400x400")

# Listbox
listbox = tk.Listbox(root, width=50, height=10)
listbox.pack(pady=10)

# Buttons
tk.Button(root, text="Add Task", width=20, command=add_task).pack(pady=2)
tk.Button(root, text="View Tasks", width=20, command=view_tasks).pack(pady=2)
tk.Button(root, text="Edit Task", width=20, command=edit_task).pack(pady=2)
tk.Button(root, text="Delete Task", width=20, command=delete_task).pack(pady=2)
tk.Button(root, text="Exit App", width=20, command=exit_app).pack(pady=10)

# Start GUI
root.mainloop()
