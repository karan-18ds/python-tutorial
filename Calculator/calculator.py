import tkinter as tk
import math

# === Functions ===
def button_click(item):
    global expression
    expression += str(item)
    input_text.set(expression)

def button_clear():
    global expression
    expression = ""
    input_text.set("")

def button_equal():
    global expression
    try:
        result = str(eval(expression))
        input_text.set(result)
        expression = result
    except:
        input_text.set("Error")
        expression = ""

def scientific_function(func):
    global expression
    try:
        value = float(expression)
        if func == "sin":
            result = math.sin(math.radians(value))
        elif func == "cos":
            result = math.cos(math.radians(value))
        elif func == "tan":
            result = math.tan(math.radians(value))
        elif func == "sqrt":
            result = math.sqrt(value)
        elif func == "log":
            result = math.log10(value)
        elif func == "fact":
            result = math.factorial(int(value))
        input_text.set(result)
        expression = str(result)
    except:
        input_text.set("Error")
        expression = ""

# === Main Window ===
window = tk.Tk()
window.title("Scientific Calculator")
window.geometry("360x580")
window.resizable(False, False)
window.configure(bg="#1e1e1e")  # Dark background

expression = ""
input_text = tk.StringVar()

# === Input Frame ===
input_frame = tk.Frame(window, bg="#1e1e1e")
input_frame.pack(side="top")

input_field = tk.Entry(
    input_frame,
    font=("Arial", 24),
    textvariable=input_text,
    width=18,
    bg="#333333",
    fg="white",
    bd=0,
    justify="right",
)
input_field.grid(row=0, column=0, ipady=20)

# === Buttons Frame ===
btns_frame = tk.Frame(window, bg="#1e1e1e")
btns_frame.pack()

# Button Style
btn_color = "#333333"
btn_fg = "white"

def create_btn(text, row, col, width=8, height=3, cmd=None):
    return tk.Button(
        btns_frame,
        text=text,
        fg=btn_fg,
        bg=btn_color,
        width=width,
        height=height,
        bd=0,
        command=cmd
    ).grid(row=row, column=col, padx=2, pady=2)

# === Scientific Row ===
create_btn("sin", 0, 0, cmd=lambda: scientific_function("sin"))
create_btn("cos", 0, 1, cmd=lambda: scientific_function("cos"))
create_btn("tan", 0, 2, cmd=lambda: scientific_function("tan"))
create_btn("√",   0, 3, cmd=lambda: scientific_function("sqrt"))

# === Scientific Row 2 ===
create_btn("log", 1, 0, cmd=lambda: scientific_function("log"))
create_btn("x!",  1, 1, cmd=lambda: scientific_function("fact"))
create_btn("^",   1, 2, cmd=lambda: button_click("**"))
create_btn("C",   1, 3, cmd=button_clear)

# === Number & Operator Buttons ===
create_btn("7", 2, 0, cmd=lambda: button_click("7"))
create_btn("8", 2, 1, cmd=lambda: button_click("8"))
create_btn("9", 2, 2, cmd=lambda: button_click("9"))
create_btn("/", 2, 3, cmd=lambda: button_click("/"))

create_btn("4", 3, 0, cmd=lambda: button_click("4"))
create_btn("5", 3, 1, cmd=lambda: button_click("5"))
create_btn("6", 3, 2, cmd=lambda: button_click("6"))
create_btn("*", 3, 3, cmd=lambda: button_click("*"))

create_btn("1", 4, 0, cmd=lambda: button_click("1"))
create_btn("2", 4, 1, cmd=lambda: button_click("2"))
create_btn("3", 4, 2, cmd=lambda: button_click("3"))
create_btn("-", 4, 3, cmd=lambda: button_click("-"))

create_btn("0", 5, 0, width=18, cmd=lambda: button_click("0"))
create_btn(".", 5, 2, cmd=lambda: button_click("."))
create_btn("+", 5, 3, cmd=lambda: button_click("+"))

# === Equal Button ===
tk.Button(
    btns_frame,
    text="=",
    fg="white",
    bg="#007acc",
    width=35,
    height=3,
    bd=0,
    command=button_equal
).grid(row=6, column=0, columnspan=4, padx=2, pady=8)

window.mainloop()
