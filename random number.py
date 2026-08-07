import tkinter as tk
from tkinter import messagebox
import random


# ---------------- Variables ----------------

secret_number = None
attempts_left = 7
score = 100
guess_history = []
game_started = False



# ---------------- Start Game ----------------

def start_game():

    global secret_number, attempts_left, score
    global guess_history, game_started


    difficulty = difficulty_var.get()


    if difficulty == "Easy":
        secret_number = random.randint(1, 50)
        attempts_left = 10
        number_range = "1 - 50"

    elif difficulty == "Hard":
        secret_number = random.randint(1, 500)
        attempts_left = 5
        number_range = "1 - 500"

    else:
        secret_number = random.randint(1, 100)
        attempts_left = 7
        number_range = "1 - 100"



    score = 100
    guess_history = []
    game_started = True



    range_label.config(
        text=f"Guess a number between {number_range}"
    )


    attempts_label.config(
        text=f"Attempts Left: {attempts_left}"
    )


    score_label.config(
        text=f"Score: {score}"
    )


    history_label.config(
        text="Previous Guesses: None"
    )


    result_label.config(
        text="Game Started!",
        fg="#4ade80"
    )


    hint_label.config(
        text=""
    )


    guess_entry.delete(
        0,
        tk.END
    )




# ---------------- Check Guess ----------------


def check_guess():

    global attempts_left, score


    if game_started == False:

        messagebox.showwarning(
            "Warning",
            "Start the game first!"
        )

        return



    try:

        guess = int(
            guess_entry.get()
        )


    except ValueError:

        messagebox.showerror(
            "Error",
            "Enter a valid number"
        )

        return



    guess_history.append(str(guess))


    history_label.config(
        text="Previous Guesses: "
        + ", ".join(guess_history)
    )



    attempts_left -= 1
    score -= 10



    difference = abs(
        secret_number - guess
    )



    if difference <= 5:

        heat = "🔥 Very Hot"

    elif difference <= 15:

        heat = "😊 Warm"

    else:

        heat = "❄ Cold"




    if guess == secret_number:


        attempts_label.config(
            text=f"Attempts Left: {attempts_left}"
        )


        result_label.config(
            text="🎉 Correct!",
            fg="#4ade80"
        )


        messagebox.showinfo(
            "Winner",
            f"You won!\nScore: {score + 10}"
        )


        return



    elif guess < secret_number:


        result_label.config(
            text=f"Too Low {heat}",
            fg="#fb7185"
        )


    else:


        result_label.config(
            text=f"Too High {heat}",
            fg="#fb7185"
        )




    attempts_label.config(
        text=f"Attempts Left: {attempts_left}"
    )


    score_label.config(
        text=f"Score: {score}"
    )



    if len(guess_history) % 2 == 0:


        if secret_number % 2 == 0:

            hint_label.config(
                text="Hint: Number is EVEN"
            )

        else:

            hint_label.config(
                text="Hint: Number is ODD"
            )



    if attempts_left == 0:


        messagebox.showinfo(
            "Game Over",
            f"You lost!\nNumber was {secret_number}"
        )


        result_label.config(
            text="Game Over",
            fg="red"
        )



    guess_entry.delete(
        0,
        tk.END
    )




# ---------------- GUI ----------------


root = tk.Tk()

root.title(
    "Number Guessing Game"
)

root.geometry(
    "600x600"
)

root.resizable(
    False,
    False
)

root.configure(
    bg="#111827"
)



header = tk.Frame(
    root,
    bg="#4f46e5",
    height=90
)

header.pack(
    fill="x"
)



tk.Label(
    header,
    text="🎮 Number Guessing Game",
    font=("Arial",24,"bold"),
    bg="#4f46e5",
    fg="white"
).pack(
    pady=25
)




card = tk.Frame(
    root,
    bg="#1f2937",
    width=500,
    height=450
)

card.pack(
    pady=25
)

card.pack_propagate(False)




tk.Label(
    card,
    text="Difficulty",
    font=("Arial",13,"bold"),
    bg="#1f2937",
    fg="white"
).pack(
    pady=10
)




difficulty_var = tk.StringVar(
    value="Medium"
)



tk.OptionMenu(
    card,
    difficulty_var,
    "Easy",
    "Medium",
    "Hard"
).pack()




tk.Button(
    card,
    text="Start New Game",
    command=start_game,
    bg="#2563eb",
    fg="white",
    font=("Arial",12,"bold"),
    width=20
).pack(
    pady=15
)



range_label = tk.Label(
    card,
    text="Press Start Game",
    bg="#1f2937",
    fg="white",
    font=("Arial",12)
)

range_label.pack()




guess_entry = tk.Entry(
    card,
    font=("Arial",18),
    justify="center"
)

guess_entry.pack(
    pady=15
)




tk.Button(
    card,
    text="Submit Guess",
    command=check_guess,
    bg="#22c55e",
    fg="white",
    font=("Arial",12,"bold")
).pack()




result_label = tk.Label(
    card,
    text="",
    bg="#1f2937",
    font=("Arial",15,"bold")
)

result_label.pack(
    pady=15
)




hint_label = tk.Label(
    card,
    text="",
    bg="#1f2937",
    fg="#facc15"
)

hint_label.pack()



attempts_label = tk.Label(
    card,
    text="Attempts Left: 7",
    bg="#1f2937",
    fg="white",
    font=("Arial",12)
)

attempts_label.pack()



score_label = tk.Label(
    card,
    text="Score: 100",
    bg="#1f2937",
    fg="white",
    font=("Arial",12)
)

score_label.pack()




history_label = tk.Label(
    card,
    text="Previous Guesses: None",
    bg="#1f2937",
    fg="#d1d5db",
    wraplength=450
)

history_label.pack(
    pady=15
)



root.mainloop()