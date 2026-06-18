from tkinter import *
from tkinter import messagebox
from student_management import open_dashboard


def login():

    username = username_entry.get()
    password = password_entry.get()

    if username == "admin" and password == "1234":
        root.destroy()
        open_dashboard()

    else:
        messagebox.showerror(
            "Error",
            "Invalid Username or Password"
        )


root = Tk()

root.title("Login System")
root.geometry("350x250")

Label(
    root,
    text="Student Management Login",
    font=("Arial", 14, "bold")
).pack(pady=15)

Label(root, text="Username").pack()

username_entry = Entry(root)
username_entry.pack(pady=5)

Label(root, text="Password").pack()

password_entry = Entry(root, show="*")
password_entry.pack(pady=5)

Button(
    root,
    text="Login",
    command=login,
    width=15
).pack(pady=20)

root.mainloop()