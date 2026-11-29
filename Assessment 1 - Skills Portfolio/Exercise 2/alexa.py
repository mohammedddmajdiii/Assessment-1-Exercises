
import tkinter as tk
from tkinter import messagebox
import random
import os

jokes = []
current_punchline = ""

def loadJokes():
    file_path = os.path.join(
        os.path.dirname(__file__),
        "..",
        "A1 - Resources",
        "randomJokes.txt"
    )

    try:
        with open(file_path, "r") as file:
            for line in file:
                line = line.strip()

                if "?" in line:
                    setup, punchline = line.split("?", 1)
                    jokes.append((setup + "?", punchline))

    except FileNotFoundError:
        messagebox.showerror("Error", "Jokes file was not found.")
        window.destroy()


def tellJoke():
    global current_punchline

    if len(jokes) == 0:
        return

    joke = random.choice(jokes)

    setup_label.config(text=joke[0])
    punchline_label.config(text="")
    current_punchline = joke[1]

    punchline_button.config(state="normal")


def showPunchline():
    punchline_label.config(text=current_punchline)


def nextJoke():
    tellJoke()


def quitApp():
    window.destroy()


window = tk.Tk()
window.title("Alexa Tell Me a Joke")
window.geometry("500x350")
window.resizable(False, False)

title_label = tk.Label(
    window,
    text="Alexa Joke Assistant",
    font=("Arial", 18, "bold")
)
title_label.pack(pady=20)

setup_label = tk.Label(
    window,
    text="Click the button to hear a joke!",
    font=("Arial", 12),
    wraplength=450
)
setup_label.pack(pady=15)

punchline_label = tk.Label(
    window,
    text="",
    font=("Arial", 12),
    wraplength=450
)
punchline_label.pack(pady=10)

joke_button = tk.Button(
    window,
    text="Alexa tell me a Joke",
    command=tellJoke,
    width=22
)
joke_button.pack(pady=8)

punchline_button = tk.Button(
    window,
    text="Show Punchline",
    command=showPunchline,
    width=22,
    state="disabled"
)
punchline_button.pack(pady=5)

next_button = tk.Button(
    window,
    text="Next Joke",
    command=nextJoke,
    width=22
)
next_button.pack(pady=5)

quit_button = tk.Button(
    window,
    text="Quit",
    command=quitApp,
    width=22
)
quit_button.pack(pady=5)

loadJokes()

if len(jokes) > 0:
    window.mainloop()
