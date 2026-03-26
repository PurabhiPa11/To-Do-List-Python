import tkinter as tk
from tkinter import messagebox

# Main window
root = tk.Tk()
root.title("To-Do List")
root.geometry("400x500")
root.configure(bg="#1e1e2f")

tasks = []

# Functions
def add_task():
    task = entry.get()
    if task != "":
        listbox.insert(tk.END, task)
        entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Enter a task!")

def delete_task():
    try:
        selected = listbox.curselection()[0]
        listbox.delete(selected)
    except:
        messagebox.showwarning("Warning", "Select a task to delete")

def mark_done():
    try:
        selected = listbox.curselection()[0]
        task = listbox.get(selected)
        listbox.delete(selected)
        listbox.insert(tk.END, "✔ " + task)
    except:
        messagebox.showwarning("Warning", "Select a task")

# Title
title = tk.Label(root, text="To-Do List", font=("Arial", 20, "bold"), bg="#1e1e2f", fg="white")
title.pack(pady=10)

# Entry box
entry = tk.Entry(root, width=30, font=("Arial", 12))
entry.pack(pady=10)

# Buttons frame
frame = tk.Frame(root, bg="#1e1e2f")
frame.pack()

add_btn = tk.Button(frame, text="Add Task", width=12, bg="#4CAF50", fg="white", command=add_task)
add_btn.grid(row=0, column=0, padx=5)

delete_btn = tk.Button(frame, text="Delete", width=12, bg="#f44336", fg="white", command=delete_task)
delete_btn.grid(row=0, column=1, padx=5)

done_btn = tk.Button(frame, text="Mark Done", width=12, bg="#2196F3", fg="white", command=mark_done)
done_btn.grid(row=0, column=2, padx=5)

# Listbox
listbox = tk.Listbox(root, width=40, height=15, font=("Arial", 12), bg="#2c2c3e", fg="white", selectbackground="#6a5acd")
listbox.pack(pady=20)

root.mainloop()