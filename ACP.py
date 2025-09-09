from tkinter import *
from tkinter import messagebox

class ACP:
    def __init__(self, master):
        self.master = master
        self.master.title(" Student Control Panel")
        self.master.geometry("400x300")

        self.label = Label(master, text="Student Control Panel", font=("Arial", 16))
        self.label.pack(pady=20)

        self.add_student_button = Button(master, text="Add Student", command=self.add_student)
        self.add_student_button.pack(pady=10)

        self.remove_student_button = Button(master, text="Remove Student", command=self.remove_student)
        self.remove_student_button.pack(pady=10)

        self.view_logs_button = Button(master, text="View Logs", command=self.view_logs)
        self.view_logs_button.pack(pady=10)

    def add_student(self):
        messagebox.showinfo("Add Student", "Functionality to add a student goes here.")

    def remove_student(self):
        messagebox.showinfo("Remove Student", "Functionality to remove a student goes here.")

    def view_logs(self):
        messagebox.showinfo("View Logs", "Functionality to view logs goes here.")