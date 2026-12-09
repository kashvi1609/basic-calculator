import tkinter as tk
from unittest import result

window = tk.Tk()
window.title("K Calculator")

first_number = None     #remember the first number
operator = None         #remember the operator

text = tk.StringVar(value="")   #the text shown on the screen 

display = tk.Label(window, textvariable=text, font=("Arial", 24), anchor="e", bg="yellow", width=15)
display.grid(row=0, column=0, columnspan=4, padx=5, pady=5, sticky="nsew")

def get_number():
    try:
        return float(text.get())
    except ValueError:
        return None       #screen was empty or had error?text

def press_digit(d):
    text.set(text.get() + d)

def press_operator(op):
    global first_number, operator
    number = get_number()
    if number is None:
        return 
    first_number = number
    operator = op
    text.set("")  #clear the screen for the next number

def press_equals():
    global first_number, operator
    second = get_number()
    if first_number is None or second is None:
        return
    
    if operator == "+":
        result = first_number + second
    elif operator == "-":
        result = first_number - second
    elif operator == "*":
        result = first_number * second
    elif operator == "/":
        if second == 0:
            text.set("Error: Division by zero")
            first_number = None
            operator = None
            return
        result = first_number / second

    if result == int(result):     #show 8 instead of 8.0
        result = int(result)
    text.set(str(result))
    first_number = None
    operator = None


def press_clear():
    global first_number, operator
    first_number = None
    operator = None
    text.set("")

def handle(label):
    if label in '0123456789':
        press_digit(label)
    elif label in '+-*/':
        press_operator(label)
    elif label == '=':
        press_equals()
    elif label == 'C':
        press_clear()

layout = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("C", 4, 2), ("+", 4, 3),
    ("=", 5, 0),
]

for label, row, col in layout:
    span = 4 if label == "=" else 1
    tk.Button(window, text=label, font=("Arial", 24), width=5, height=2, command=lambda v=label: handle(v)).grid(row=row, column=col, columnspan=span, sticky="nsew", padx=2, pady=2)

window.mainloop()
