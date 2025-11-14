from pandas import *
from tkinter import *
from tkinter import messagebox
import random

website_value = None
email_value = None
password_value = None


# ---------------------------- PASSWORD GENERATOR ------------------------------- #


def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
               'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P',
               'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)

    password_list = []

    for char in range(nr_letters):
        password_list.append(random.choice(letters))

    for char in range(nr_symbols):
        password_list += random.choice(symbols)

    for char in range(nr_numbers):
        password_list += random.choice(numbers)

    random.shuffle(password_list)

    generated_password = ""
    for char in password_list:
        generated_password += char

    password.delete(0,END)
    password.focus()
    password.insert(0, generated_password)

# ---------------------------- SAVE PASSWORD ------------------------------- #

def add():
    global website_value,email_value,password_value

    website_value = website.get()
    email_value = email.get()
    password_value = password.get()

    if not website_value or not email_value or  not password_value:
        error = messagebox.showerror(title="OOPS", message="dont leave any fields empty")

    else:
        is_ok = messagebox.askokcancel(title=website_value,message=f"website: {website_value} \nemail: {email_value}"
                                                                   f"\npassword:{password_value}")
        pass_set = f"{website_value}    |    {email_value}    |    {password_value} \n"
        website.delete(0,END)
        password.delete(0, END)

        with open("./passwords.txt", "a") as text:
            txt = text.write(pass_set)




# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("password manager")
window.config(padx=20,pady=20,bg="white")

canvas = Canvas(width=200,height=200,bg="white",highlightthickness=0)
pass_photo = PhotoImage(file="logo.png")
canvas.create_image(100,100,image=pass_photo)

website_label = Label(text="Website: ")
email_label = Label(text="email/username: ")
password_label = Label(text="password: ")

website = Entry(width=35)
email = Entry(width=35)
password = Entry(width=21)

generate_pass_button = Button(text="Generate Password",width=14,command=generate_password)
add_button = Button(command=add,text="add",width=36)

canvas.grid(row=1,column=2)

website_label.grid(row=2,column=1)
email_label.grid(row=3,column=1)
password_label.grid(row=4,column=1)

website.grid(row=2,column=2,columnspan=2,sticky="ew")
email.grid(row=3,column=2,columnspan=2,sticky="ew")
password.grid(row=4,column=2,sticky="ew")

generate_pass_button.grid(row=4,column=3,sticky="ew")
add_button.grid(row=5,column=2,columnspan=2,sticky="ew")

website.focus()
email.insert(0,"bob@gmail.com")

window.mainloop()