import tkinter as tk
from tkinter import messagebox
import database
import admin
import user

root = tk.Tk()
root.title("Event Management System - Login")
root.geometry("400x300")

tk.Label(root, text="Login", font=("Arial", 18)).pack(pady=10)

tk.Label(root, text="User ID").pack()
entry_user = tk.Entry(root)
entry_user.pack()

tk.Label(root, text="Password").pack()
entry_pass = tk.Entry(root, show="*")
entry_pass.pack()


def login():
    uid = entry_user.get()
    pwd = entry_pass.get()

    if uid == "" or pwd == "":
        messagebox.showwarning("Error", "Fields cannot be empty!")
        return

    role = database.check_login(uid, pwd)

    if role == "admin":
        root.destroy()
        admin.open_admin_panel()

    elif role == "user":
        root.destroy()
        user.open_user_panel(uid)

    else:
        messagebox.showerror("Invalid", "Wrong ID or Password!")


tk.Button(root, text="Login", command=login).pack(pady=10)
tk.Button(root, text="Cancel", command=root.quit).pack()

root.mainloop()