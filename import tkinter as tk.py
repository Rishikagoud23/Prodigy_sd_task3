import tkinter as tk
from tkinter import messagebox
import json
import os

FILE_NAME = "contacts.json"

def load_contacts():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    return []

def save_contacts():
    with open(FILE_NAME, "w") as f:
        json.dump(contacts, f, indent=4)

def add_contact():
    name = name_entry.get()
    phone = phone_entry.get()
    email = email_entry.get()

    if not name or not phone or not email:
        messagebox.showerror("Error", "All fields are required")
        return

    contacts.append({"name": name, "phone": phone, "email": email})
    save_contacts()
    clear_fields()
    refresh_list()
    messagebox.showinfo("Success", "Contact added successfully")

def update_contact():
    selected = listbox.curselection()
    if not selected:
        return

    index = selected[0]
    contacts[index]["name"] = name_entry.get()
    contacts[index]["phone"] = phone_entry.get()
    contacts[index]["email"] = email_entry.get()
    save_contacts()
    refresh_list()
    messagebox.showinfo("Updated", "Contact updated successfully")

def delete_contact():
    selected = listbox.curselection()
    if not selected:
        return

    contacts.pop(selected[0])
    save_contacts()
    refresh_list()
    clear_fields()

def select_contact(event):
    selected = listbox.curselection()
    if not selected:
        return

    contact = contacts[selected[0]]
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)

    name_entry.insert(0, contact["name"])
    phone_entry.insert(0, contact["phone"])
    email_entry.insert(0, contact["email"])

def refresh_list():
    listbox.delete(0, tk.END)
    for c in contacts:
        listbox.insert(tk.END, c["name"])

def clear_fields():
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)

# GUI Setup
root = tk.Tk()
root.title("Contact Management System")
root.geometry("420x420")

contacts = load_contacts()

tk.Label(root, text="Contact Management System", font=("Arial", 16, "bold")).pack(pady=10)

frame = tk.Frame(root)
frame.pack()

tk.Label(frame, text="Name").grid(row=0, column=0)
tk.Label(frame, text="Phone").grid(row=1, column=0)
tk.Label(frame, text="Email").grid(row=2, column=0)

name_entry = tk.Entry(frame)
phone_entry = tk.Entry(frame)
email_entry = tk.Entry(frame)

name_entry.grid(row=0, column=1)
phone_entry.grid(row=1, column=1)
email_entry.grid(row=2, column=1)

tk.Button(root, text="Add Contact", command=add_contact).pack(pady=5)
tk.Button(root, text="Update Contact", command=update_contact).pack()
tk.Button(root, text="Delete Contact", command=delete_contact).pack(pady=5)

listbox = tk.Listbox(root)
listbox.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
listbox.bind("<<ListboxSelect>>", select_contact)

refresh_list()
root.mainloop()
