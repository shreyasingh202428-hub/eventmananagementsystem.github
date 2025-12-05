import tkinter as tk

def open_admin_panel():
    win = tk.Tk()
    win.title("Admin Panel")
    win.geometry("400x300")

    tk.Label(win, text="Welcome Admin!", font=("Arial", 18)).pack(pady=20)

    win.mainloop()
from tkinter import messagebox

def save_event(name, date, location, win):
    if name == "" or date == "" or location == "":
        messagebox.showwarning("Error", "All fields are required!")
        return
    
    with open("events.txt", "a") as f:
        f.write(f"{name},{date},{location}\n")

    messagebox.showinfo("Success", "Event added successfully!")
    win.destroy()


def open_add_event_window():
    win = tk.Toplevel()
    win.title("Add Event")
    win.geometry("350x300")

    tk.Label(win, text="Add New Event", font=("Arial", 16)).pack(pady=10)

    tk.Label(win, text="Event Name").pack()
    entry_name = tk.Entry(win)
    entry_name.pack()

    tk.Label(win, text="Date").pack()
    entry_date = tk.Entry(win)
    entry_date.pack()

    tk.Label(win, text="Location").pack()
    entry_location = tk.Entry(win)
    entry_location.pack()

    tk.Button(
        win, 
        text="Save Event", 
        command=lambda: save_event(entry_name.get(), entry_date.get(), entry_location.get(), win)
    ).pack(pady=15)


def open_admin_panel():
    win = tk.Tk()
    win.title("Admin Panel")
    win.geometry("400x300")

    tk.Label(win, text="Welcome Admin!", font=("Arial", 18)).pack(pady=20)

    tk.Button(win, text="Add Event", font=("Arial", 14), command=open_add_event_window).pack(pady=10)

    win.mainloop()   