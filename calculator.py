
import tkinter as tk
import math
import random

root = tk.Tk()
root.title("calculator")
root.geometry("360x600")
root.configure(bg="black")

expression = ""


display = tk.Entry(
    root,
    font=("Helvetica", 32),
    bg="black",
    fg="white",
    bd=0,
    justify="right"
)

display.pack(fill="both", padx=10, pady=20)

def press(value):
    global expression
    expression += str(value)
    display.delete(0, tk.END)
    display.insert(0, expression)

def clear():
    global expression
    expression = ""
    display.delete(0, tk.END)

def calculate():
    global expression
    try:
        result = str(eval(expression))
        display.delete(0, tk.END)
        display.insert(0, result)
        expression = result
    except:
        display.delete(0, tk.END)
        display.insert(0, "Error")
        expression = ""

def rand():
    display.delete(0, tk.END)
    display.insert(0, random.random())

def sinh():
    value = float(display.get())
    display.delete(0, tk.END)
    display.insert(0, math.sinh(value))

def cosh():
    value = float(display.get())
    display.delete(0, tk.END)
    display.insert(0, math.cosh(value))

def tanh():
    value = float(display.get())
    display.delete(0, tk.END)
    display.insert(0, math.tanh(value))

def pi():
    press(math.pi)


def create_button(text, row, col, command, color="#2c2c2c", op=False):

    if op:
        color = "#ff9500"

    button = tk.Button(
        frame,
        text=text,
        width=5,
        height=2,
        font=("Helvetica",16),
        bg=color,
        fg="white",
bd=0,
command=command)

    button.grid(row=row, column=col, padx=6, pady=6)

frame = tk.Frame(root, bg="black")
frame.pack()

create_button("Rand",0,0,rand)
create_button("sinh",0,1,sinh)
create_button("cosh",0,2,cosh)
create_button("tanh",0,3,tanh)
create_button("π",0,4,pi)
create_button("Rad",0,5,lambda: None)

create_button("⌫",1,0,clear)
create_button("C",1,1,clear)
create_button("%",1,2,lambda: press("%"))
create_button("÷",1,3,lambda: press("/"),op=True)

create_button("7",2,0,lambda: press("7"))
create_button("8",2,1,lambda: press("8"))
create_button("9",2,2,lambda: press("9"))
create_button("×",2,3,lambda: press("*"),op=True)

create_button("4",3,0,lambda: press("4"))
create_button("5",3,1,lambda: press("5"))
create_button("6",3,2,lambda: press("6"))
create_button("-",3,3,lambda: press("-"),op=True)

create_button("1",4,0,lambda: press("1"))
create_button("2",4,1,lambda: press("2"))
create_button("3",4,2,lambda: press("3"))
create_button("+",4,3,lambda: press("+"),op=True)

create_button("+/-",5,0,lambda: press("-"))
create_button("0",5,1,lambda: press("0"))
create_button(".",5,2,lambda: press("."))
create_button("=",5,3,calculate,op=True)

root.mainloop()