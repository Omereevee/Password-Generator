import json
from json import JSONDecodeError
from tkinter import *
from tkinter import messagebox
import random

# -------------------------------- GLOBAL VARIABLES -------------------------------- #
# These will store the current text from the entry boxes
website_value = None
email_value = None
password_value = None


# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_password():
    """Generate a random password and insert it into the password entry box."""

    letters = list('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ')
    numbers = list('0123456789')
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    # Random counts
    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)

    # Create password list
    password_list = []

    for char in range(nr_letters):
        password_list.append(random.choice(letters))

    for char in range(nr_symbols):
        password_list.append(random.choice(symbols))

    for char in range(nr_numbers):
        password_list.append(random.choice(numbers))

    # Shuffle everything
    random.shuffle(password_list)

    # Convert list → string
    generated_password = "".join(password_list)

    # Update entry
    password.delete(0, END)
    password.insert(0, generated_password)
    password.focus()


# --------------------------- SEARCH PASSWORD ------------------------------ #
def search():
    global website_value
    website_value = website.get()  # user types website here

    try:
        # Read JSON file
        with open("passwords.json", "r") as data_file:
            data = json.load(data_file)

        # If website key exists → show info
        if website_value in data:
            messagebox.showinfo(
                title=website_value,
                message=f"username: {data[website_value]['email']}\n"
                        f"password: {data[website_value]['password']}")
        else:
            messagebox.showerror(title="OOPS", message=f"NO DATA FILE FOUND")

        # Clear entries
        password.delete(0, END)
        website.delete(0, END)

    except FileNotFoundError:
        # No passwords.json file exists
        messagebox.showerror(title="OOPS", message="No password file found.")


# ---------------------------- SAVE PASSWORD ------------------------------- #
def add():
    """Save current website/email/password into the JSON file."""

    global website_value, email_value, password_value

    # Collect user input
    website_value = website.get()
    email_value = email.get()
    password_value = password.get()

    # New data to be added
    new_data = {
        website_value: {
            "email": email_value,
            "password": password_value
        }
    }

    # Check for empty fields
    if not website_value or not email_value or not password_value:
        messagebox.showerror(title="OOPS", message="Don't leave any fields empty!")
        return

    try:
        # Try loading existing data
        with open("passwords.json", "r") as data_file:
            data = json.load(data_file)

    except FileNotFoundError:
        # If file doesn't exist → create and write new data
        with open("passwords.json", "w") as data_file:
            json.dump(new_data, data_file, indent=4)

    except JSONDecodeError:
        with open("passwords.json", "w") as data_file:
            json.dump(new_data, data_file, indent=4)

    else:
        # If file exists → update it with new data
        data.update(new_data)
        with open("passwords.json", "w") as data_file:
            json.dump(data, data_file, indent=4)

    finally:
        # Clear fields after saving
        website.delete(0, END)
        password.delete(0, END)


# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Password Manager")
window.config(padx=20, pady=20, bg="white")

# Logo image
canvas = Canvas(width=200, height=200, bg="white", highlightthickness=0)
pass_photo = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=pass_photo)
canvas.grid(row=1, column=2)

# Labels
website_label = Label(text="Website:")
email_label = Label(text="Email/Username:")
password_label = Label(text="Password:")

website_label.grid(row=2, column=1)
email_label.grid(row=3, column=1)
password_label.grid(row=4, column=1)

# Entry boxes
website = Entry(width=35)
email = Entry(width=35)
password = Entry(width=21)

website.grid(row=2, column=2, sticky="ew")
email.grid(row=3, column=2, columnspan=2, sticky="ew")
password.grid(row=4, column=2, sticky="ew")

# Buttons
generate_pass_button = Button(text="Generate Password", width=14, command=generate_password)
add_button = Button(text="Add", width=36, command=add)
search_button = Button(text="Search", command=search)

generate_pass_button.grid(row=4, column=3, sticky="ew")
add_button.grid(row=5, column=2, columnspan=2, sticky="ew")
search_button.grid(row=2, column=3, sticky="ew")

# Default email + focus
website.focus()
email.insert(0, "bob@gmail.com")

window.mainloop()
