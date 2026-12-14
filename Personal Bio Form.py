
from tkinter import *

window = Tk()
window.title('Personal Bio Form')
window.geometry('400x450')

title = Label(window, text='Personal Bio Form', fg='white', bg='purple', width=40)
title.grid(row=0, column=0, columnspan=2, padx=10, pady=10)

name_label = Label(window, text='Name:', fg='black', bg='white')
name_label.grid(row=1, column=0, padx=10, pady=5)

name_entry = Entry(window, fg='blue', bg='lightyellow', width=25)
name_entry.grid(row=1, column=1, padx=10, pady=5)

age_label = Label(window, text='Age:', fg='black', bg='white')
age_label.grid(row=2, column=0, padx=10, pady=5)

age_entry = Entry(window, fg='blue', bg='lightyellow', width=25)
age_entry.grid(row=2, column=1, padx=10, pady=5)

hobby_label = Label(window, text='Hobby:', fg='black', bg='white')
hobby_label.grid(row=3, column=0, padx=10, pady=5)

hobby_entry = Entry(window, fg='blue', bg='lightyellow', width=25)
hobby_entry.grid(row=3, column=1, padx=10, pady=5)

city_label = Label(window, text='City:', fg='black', bg='white')
city_label.grid(row=4, column=0, padx=10, pady=5)

city_entry = Entry(window, fg='blue', bg='lightyellow', width=25)
city_entry.grid(row=4, column=1, padx=10, pady=5)

about_frame = Frame(window, relief=RAISED, borderwidth=3)
about_frame.grid(row=5, column=0, columnspan=2, padx=10, pady=5)

about_label = Label(about_frame, text='About Me:')
about_label.pack()

about_text = Text(about_frame, fg='green', bg='lightyellow', width=40, height=4)
about_text.pack()

def show_bio():
    name = name_entry.get()
    age = age_entry.get()
    hobby = hobby_entry.get()
    city = city_entry.get()
    about = about_text.get('1.0', END)

    result = 'My Personal Bio\n\n'
    result += 'Name: ' + name + '\n'
    result += 'Age: ' + age + '\n'
    result += 'Hobby: ' + hobby + '\n'
    result += 'City: ' + city + '\n'
    result += 'About Me: ' + about

    bio_window = Toplevel(window)
    bio_window.title('My Bio')
    bio_window.geometry('350x300')

    bio_label = Label(bio_window, text=result, fg='purple', bg='lightyellow')
    bio_label.pack(padx=10, pady=10)

submit = Button(window, text='Show My Bio', bg='purple', fg='white', width=20, command=show_bio)
submit.grid(row=6, column=0, columnspan=2, padx=10, pady=10)

window.mainloop()
