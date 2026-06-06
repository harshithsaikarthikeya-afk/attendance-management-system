import tkinter as tk
from tkinter import messagebox
import csv
import os

FILE_NAME = "students.csv"

def add_student():
    name = entry_name.get()
    if name == "":
        messagebox.showerror("Error", "Enter Student Name")
        return
    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, "Absent"])
    load_students()
    entry_name.delete(0, tk.END)

def mark_present():
    selected = listbox.curselection()
    if not selected:
        return
    index = selected[0]
    data = []
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        data = list(reader)
    data[index][1] = "Present"
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(data)
    load_students()

def load_students():
    listbox.delete(0, tk.END)
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                listbox.insert(tk.END, f"{row[0]} - {row[1]}")

root = tk.Tk()
root.title("Attendance Management System")
root.geometry("500x400")

tk.Label(root,text="Attendance Management System",font=("Arial",16)).pack(pady=10)
entry_name = tk.Entry(root,width=30)
entry_name.pack()

tk.Button(root,text="Add Student",command=add_student).pack(pady=5)
tk.Button(root,text="Mark Present",command=mark_present).pack(pady=5)

listbox = tk.Listbox(root,width=50,height=12)
listbox.pack(pady=10)

load_students()
root.mainloop()
