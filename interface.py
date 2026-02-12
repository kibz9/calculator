import tkinter as tk
import math


def click(value):
    current = entry.get()
    if current == "Error" or current == "0":
        entry.delete(0, tk.END)
        entry.insert(0, value)
    else:
        entry.delete(0, tk.END)
        entry.insert(0, current + value)

def backspace():
    current= entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current[:-1])

def square_root():
    try:
        value = float(entry.get())
        result = math.sqrt(value)
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")
def clear():
    entry.delete(0, tk.END)
    entry.insert(0, "0")

def backspace():
    """Remove the last character"""
    current = entry.get()
    if current and current != "0":
        entry.delete(0, tk.END)
        entry.insert(0, current[:-1])
    else:
        clear()

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def sqrt():
    """Calculate square root"""
    try:
        value = float(entry.get())
        result = math.sqrt(value)
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def power():
    """Add power operator"""
    current = entry.get()
    if current != "Error":
        entry.delete(0, tk.END)
        entry.insert(0, current + "**")

def percentage():
    """Calculate percentage"""
    try:
        result = float(entry.get()) / 100
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def toggle_sign():
    """Toggle positive/negative"""
    try:
        value = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(-value))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")


root = tk.Tk()
root.title("Python Calculator")
root.geometry("350x500")
root.resizable(False, False)



entry = tk.Entry(root, font=("Arial", 24), justify="right")
entry.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=10, pady=10)
entry.insert(0, "0")


buttons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("C", 4, 2), ("+", 4, 3),
]

for (text, row, col) in buttons:
    if text == "C":
        button = tk.Button(root, text=text, font=("Arial", 16),
                           command=clear)
    else:
        button = tk.Button(root, text=text, font=("Arial", 16),
                           command=lambda t=text: click(t))

    button.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)


backspace_btn = tk.Button(root, text="←", font=("Arial", 14), command=backspace)
backspace_btn.grid(row=5, column=0, sticky="nsew", padx=2, pady=2)

sqrt_btn = tk.Button(root, text="√", font=("Arial", 14), command=sqrt)
sqrt_btn.grid(row=5, column=1, sticky="nsew", padx=2, pady=2)

power_btn = tk.Button(root, text="^", font=("Arial", 14), command=power)
power_btn.grid(row=5, column=2, sticky="nsew", padx=2, pady=2)

sign_btn = tk.Button(root, text="+/-", font=("Arial", 14), command=toggle_sign)
sign_btn.grid(row=5, column=3, sticky="nsew", padx=2, pady=2)


percent_btn = tk.Button(root, text="%", font=("Arial", 14), command=percentage)
percent_btn.grid(row=6, column=0, columnspan=2, sticky="nsew", padx=2, pady=2)

equal_button = tk.Button(root, text="=", font=("Arial", 16),
                         command=calculate)
equal_button.grid(row=6, column=2, columnspan=2, sticky="nsew", padx=2, pady=2)


for i in range(7):
    root.grid_rowconfigure(i, weight=1)

for i in range(4):
    root.grid_columnconfigure(i, weight=1)

root.mainloop()
