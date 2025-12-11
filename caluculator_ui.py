import tkinter as tk
from tkinter import messagebox

def add():
    try:
        n1 = float(entry1.get())
        n2 = float(entry2.get())
        result.set(n1 + n2)
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers")

def sub():
    try:
        n1 = float(entry1.get())
        n2 = float(entry2.get())
        result.set(n1 - n2)
    except ValueError:
        messagebox.showerror("Error", "Invalid input")

def mul():
    try:
        n1 = float(entry1.get())
        n2 = float(entry2.get())
        result.set(n1 * n2)
    except ValueError:
        messagebox.showerror("Error", "Invalid input")

def div():
    try:
        n1 = float(entry1.get())
        n2 = float(entry2.get())
        if n2 == 0:
            messagebox.showerror("Error", "Division by zero is not allowed")
        else:
            result.set(n1 / n2)
    except ValueError:
        messagebox.showerror("Error", "Invalid input")

root = tk.Tk()
root.title("Simple Calculator")
root.geometry("300x300")
root.config(bg="lightblue")

tk.Label(root, text="Enter first number:", bg="lightblue").pack()
entry1 = tk.Entry(root)
entry1.pack()

tk.Label(root, text="Enter second number:", bg="lightblue").pack()
entry2 = tk.Entry(root)
entry2.pack()

tk.Button(root, text="Add", width=20, command=add).pack(pady=5)
tk.Button(root, text="Subtract", width=20, command=sub).pack(pady=5)
tk.Button(root, text="Multiply", width=20, command=mul).pack(pady=5)
tk.Button(root, text="Divide", width=20, command=div).pack(pady=5)

result = tk.StringVar()
tk.Label(root, text="Result:", bg="lightblue").pack(pady=5)
tk.Label(root, textvariable=result, bg="white", width=20).pack()

root.mainloop()
