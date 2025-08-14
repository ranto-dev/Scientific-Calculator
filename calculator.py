import customtkinter as ctk
from tkinter import messagebox
import math

# Configuration du thème
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Fenêtre principale
app = ctk.CTk()
app.title("Scientific Calculator")
app.geometry("400x600")
app.resizable(False, False)

# Champ d'affichage
entry = ctk.CTkEntry(app, width=380, height=50, font=("Arial", 18), justify="right")
entry.grid(row=0, column=0, columnspan=5, padx=10, pady=10)


# Fonction de gestion des clics
def click(button_text):
    if button_text == "=":
        try:
            expr = entry.get().replace("^", "**")
            result = eval(expr)
            entry.delete(0, "end")
            entry.insert("end", str(result))
        except Exception:
            messagebox.showerror("Error", "Invalid Input")

    elif button_text == "C":
        entry.delete(0, "end")

    elif button_text == "log":
        try:
            value = float(entry.get())
            entry.delete(0, "end")
            entry.insert("end", str(math.log10(value)))
        except Exception:
            messagebox.showerror("Error", "Invalid Input")

    elif button_text == "exp":
        try:
            value = float(entry.get())
            entry.delete(0, "end")
            entry.insert("end", str(math.exp(value)))
        except Exception:
            messagebox.showerror("Error", "Invalid Input")

    elif button_text == "sin":
        try:
            value = math.radians(float(entry.get()))
            entry.delete(0, "end")
            entry.insert("end", str(math.sin(value)))
        except Exception:
            messagebox.showerror("Error", "Invalid Input")

    elif button_text == "cos":
        try:
            value = math.radians(float(entry.get()))
            entry.delete(0, "end")
            entry.insert("end", str(math.cos(value)))
        except Exception:
            messagebox.showerror("Error", "Invalid Input")

    elif button_text == "tan":
        try:
            value = math.radians(float(entry.get()))
            entry.delete(0, "end")
            entry.insert("end", str(math.tan(value)))
        except Exception:
            messagebox.showerror("Error", "Invalid Input")

    elif button_text == "n!":
        try:
            value = float(entry.get())
            if value.is_integer() and value >= 0:
                entry.delete(0, "end")
                entry.insert("end", str(math.factorial(int(value))))
            else:
                raise ValueError
        except Exception:
            messagebox.showerror(
                "Error", "Factorial works only for non-negative integers"
            )

    else:
        entry.insert("end", button_text)


# Boutons
buttons = [
    "7",
    "8",
    "9",
    "/",
    "log",
    "4",
    "5",
    "6",
    "*",
    "exp",
    "1",
    "2",
    "3",
    "-",
    "^",
    "0",
    ".",
    "=",
    "+",
    "C",
    "sin",
    "cos",
    "tan",
    "n!",
]

row_val = 1
col_val = 0

for button in buttons:
    btn = ctk.CTkButton(
        app,
        text=button,
        width=70,
        height=50,
        font=("Arial", 16),
        command=lambda b=button: click(b),
    )
    btn.grid(row=row_val, column=col_val, padx=5, pady=5)
    col_val += 1
    if col_val > 4:
        col_val = 0
        row_val += 1

app.mainloop()
