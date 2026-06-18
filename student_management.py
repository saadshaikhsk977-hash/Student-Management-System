from tkinter import *
from tkinter import messagebox


students=[]


def open_dashboard():

    window=Tk()

    window.title("Student Management System")
    window.geometry("600x500")

    def add_student():

        name=name_entry.get()
        roll=roll_entry.get()

        if name=="" or roll=="":

            messagebox.showwarning(
                "Warning",
                "Fill all fields"
            )

            return

        student=f"{roll} - {name}"

        students.append(student)

        listbox.insert(END,student)

        name_entry.delete(0,END)
        roll_entry.delete(0,END)


    def delete_student():

        selected=listbox.curselection()

        if selected:

            listbox.delete(selected[0])

        else:

            messagebox.showwarning(
                "Warning",
                "Select student"
            )


    def update_student():

        selected=listbox.curselection()

        if selected:

            index=selected[0]

            new_name=name_entry.get()
            new_roll=roll_entry.get()

            updated=f"{new_roll} - {new_name}"

            listbox.delete(index)

            listbox.insert(index,updated)

            messagebox.showinfo(
                "Success",
                "Updated Successfully"
            )

            name_entry.delete(0,END)
            roll_entry.delete(0,END)

        else:

            messagebox.showwarning(
                "Warning",
                "Select Student"
            )


    def search_student():

        search=roll_entry.get()

        found=False

        for i in range(listbox.size()):

            item=listbox.get(i)

            if search in item:

                listbox.selection_clear(0,END)

                listbox.selection_set(i)

                listbox.activate(i)

                found=True
                break

        if not found:

            messagebox.showinfo(
                "Result",
                "Student not found"
            )


    Label(
        window,
        text="Student Management System",
        font=("Arial",14,"bold")
    ).pack(pady=10)

    Label(window,text="Student Name").pack()

    name_entry=Entry(window,width=30)
    name_entry.pack()

    Label(window,text="Roll Number").pack()

    roll_entry=Entry(window,width=30)
    roll_entry.pack()

    Button(
        window,
        text="Add Student",
        command=add_student,
        width=20
    ).pack(pady=5)

    Button(
        window,
        text="Update Student",
        command=update_student,
        width=20
    ).pack(pady=5)

    Button(
        window,
        text="Delete Student",
        command=delete_student,
        width=20
    ).pack(pady=5)

    Button(
        window,
        text="Search Student",
        command=search_student,
        width=20
    ).pack(pady=5)

    listbox=Listbox(
        window,
        width=50,
        height=10
    )

    listbox.pack(pady=20)

    window.mainloop()