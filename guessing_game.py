import tkinter as tk
from tkinter import messagebox
import random

# Generate random number
secret_number = random.randint(1, 100)
attempts = 0

# Function to check guess
def check_guess():
    global attempts

    try:
        guess = int(entry_guess.get())
        attempts += 1

        if guess > secret_number:
            label_result.config(text="📈 Too High! Try Again")

        elif guess < secret_number:
            label_result.config(text="📉 Too Low! Try Again")

        else:
            messagebox.showinfo(
                "Congratulations!",
                f"🎉 Correct Guess!\n\nNumber: {secret_number}\nAttempts: {attempts}"
            )
            reset_game()

        label_attempts.config(text=f"Attempts: {attempts}")
        entry_guess.delete(0, tk.END)

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number.")

# Function to reset game
def reset_game():
    global secret_number, attempts

    secret_number = random.randint(1, 100)
    attempts = 0

    label_result.config(text="Guess a number between 1 and 100")
    label_attempts.config(text="Attempts: 0")
    entry_guess.delete(0, tk.END)

# Main window
root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("500x400")
root.configure(bg="#1e1e2f")
root.resizable(False, False)

# Title
label_title = tk.Label(
    root,
    text="🎮 Number Guessing Game",
    font=("Arial", 22, "bold"),
    bg="#1e1e2f",
    fg="white"
)
label_title.pack(pady=20)

# Instruction
label_instruction = tk.Label(
    root,
    text="I have selected a number between 1 and 100",
    font=("Arial", 12),
    bg="#1e1e2f",
    fg="#dcdcdc"
)
label_instruction.pack(pady=5)

# Entry box
entry_guess = tk.Entry(
    root,
    font=("Arial", 16),
    justify="center",
    width=15
)
entry_guess.pack(pady=20)

# Guess button
btn_guess = tk.Button(
    root,
    text="Check Guess",
    font=("Arial", 14, "bold"),
    bg="#4CAF50",
    fg="white",
    padx=15,
    pady=8,
    command=check_guess
)
btn_guess.pack(pady=10)

# Result label
label_result = tk.Label(
    root,
    text="Guess a number between 1 and 100",
    font=("Arial", 14),
    bg="#1e1e2f",
    fg="#FFD700"
)
label_result.pack(pady=15)

# Attempts label
label_attempts = tk.Label(
    root,
    text="Attempts: 0",
    font=("Arial", 12, "bold"),
    bg="#1e1e2f",
    fg="white"
)
label_attempts.pack(pady=5)

# Reset button
btn_reset = tk.Button(
    root,
    text="Restart Game",
    font=("Arial", 12, "bold"),
    bg="#ff5722",
    fg="white",
    padx=12,
    pady=6,
    command=reset_game
)
btn_reset.pack(pady=20)

# Run app
root.mainloop()
