import tkinter as tk
import database

def open_user_panel(userid):
    win = tk.Tk()
    win.title("User Panel")
    win.geometry("400x400")

    tk.Label(win, text=f"Welcome, {userid}", font=("Arial", 18)).pack(pady=10)

    def show_vendors():
        data = database.get_vendors()
        list_win = tk.Toplevel(win)
        list_win.title("Vendors")
        tk.Label(list_win, text="Available Vendors:", font=("Arial", 14)).pack()

        for v in data:
            tk.Label(list_win, text=f"{v['name']} - {v['service']}").pack()

    tk.Button(win, text="View Vendors", command=show_vendors).pack(pady=10)

    tk.Button(win, text="Exit", command=win.destroy).pack(pady=20)

    win.mainloop()