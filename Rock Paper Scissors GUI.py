from tkinter import *
import random


window = Tk()
window.title("Rock Paper Scissors Game")
window.geometry("500x500")
window.config(bg="#61B4F0")


choices = ["Rock", "Paper", "Scissors"]


def play(user_choice):
    computer_choice = random.choice(choices)

    user_label.config(text="You chose: " + user_choice)
    computer_label.config(text="Computer chose: " + computer_choice)

    if user_choice == computer_choice:
        result_label.config(text="It's a Tie!", fg="blue")

    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result_label.config(text="You Win!", fg="green")

    else:
        result_label.config(text="Computer Wins!", fg="red")



def reset():
    user_label.config(text="You chose: ")
    computer_label.config(text="Computer chose: ")
    result_label.config(text="Choose your move!", fg="black")



title = Label(window, text="ROCK PAPER SCISSORS", font=("Arial", 22, "bold"), bg="#61B4F0", fg="#083C77")
title.pack(pady=25)


instruction = Label(window, text="Choose your move:", font=("Arial", 15), bg="#61B4F0")
instruction.pack(pady=10)


rock_button = Button(window, text="ROCK", font=("Arial", 14, "bold"), bg="#FFCA28", width=12, command=lambda: play("Rock"))
rock_button.pack(pady=8)

paper_button = Button(window, text="PAPER", font=("Arial", 14, "bold"), bg="#66BB6A", width=12, command=lambda: play("Paper"))
paper_button.pack(pady=8)

scissors_button = Button(window, text="SCISSORS", font=("Arial", 14, "bold"), bg="#42A5F5", width=12, command=lambda: play("Scissors"))
scissors_button.pack(pady=8)


user_label = Label(window, text="You chose: ", font=("Arial", 13), bg="#61B4F0")
user_label.pack(pady=8)

computer_label = Label(window, text="Computer chose: ", font=("Arial", 13), bg="#61B4F0")
computer_label.pack(pady=8)


result_label = Label(window, text="Choose your move!", font=("Arial", 18, "bold"), bg="#61B4F0")
result_label.pack(pady=15)


reset_button = Button(window, text="PLAY AGAIN", font=("Arial", 12, "bold"), bg="#FF7043", fg="white", command=reset)
reset_button.pack(pady=10)


window.mainloop()
