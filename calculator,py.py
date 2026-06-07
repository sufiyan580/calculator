from tkinter import *

window = Tk()
window.geometry("400x500")
window.title("CALCULATOR")


a = Label(window, text="STANDARD", font=("Arial", 12))
a.grid(row=0, column=0, sticky="w", padx=10, pady=10)


box1 = Entry(window, font=("Arial", 24), justify="right", bd=10, relief="sunken")
box1.grid(row=1, column=0, padx=10, pady=10, columnspan=4)
box1.insert(0, "0")

def button_click(value):
    current = box1.get()
    if current == "0":
        box1.delete(0, END)
    if current and current[-1] in "+-/*" and value in "+-/*":
        box1.delete(len(current)-1, END)
    box1.insert(END, value)

def calculate_clear():
    box1.delete(0, END)
    box1.insert(0, "0")

def calculate_percentage():
    try:
        current = float(box1.get())
        result = current / 100
        box1.delete(0, END)
        box1.insert(0, str(result))
    except:
        box1.delete(0, END)
        box1.insert(0, "Error")

def calculate_result():
    try:
        result = eval(box1.get())
        box1.delete(0, END)
        box1.insert(0, str(result))
    except:
        box1.delete(0, END)
        box1.insert(0, "Error")

def backspace():
    current = box1.get()
    if len(current) > 1:
        box1.delete(len(current)-1, END)
    else:
        box1.delete(0, END)
        box1.insert(0, "0")

# Layout config
for i in range(4):
    window.columnconfigure(i, weight=1)

# Buttons
b1 = Button(text="CE", command=calculate_clear)
b1.grid(row=2, column=0, padx=5, pady=5, sticky="nsew")

b2 = Button(text="C", command=calculate_clear)
b2.grid(row=2, column=1, padx=5, pady=5, sticky="nsew")

b3 = Button(text=".", command=lambda: button_click("."))
b3.grid(row=2, column=2, padx=5, pady=5, sticky="nsew")

b4 = Button(text="X", command=backspace)
b4.grid(row=2, column=3, padx=5, pady=5, sticky="nsew")

b5 = Button(text="7", command=lambda: button_click("7"))
b5.grid(row=3, column=0, padx=5, pady=5, sticky="nsew")

b6 = Button(text="8", command=lambda: button_click("8"))
b6.grid(row=3, column=1, padx=5, pady=5, sticky="nsew")

b7 = Button(text="9", command=lambda: button_click("9"))
b7.grid(row=3, column=2, padx=5, pady=5, sticky="nsew")

b8 = Button(text="/", command=lambda: button_click("/"))
b8.grid(row=3, column=3, padx=5, pady=5, sticky="nsew")

b9 = Button(text="4", command=lambda: button_click("4"))
b9.grid(row=4, column=0, padx=5, pady=5, sticky="nsew")

b10 = Button(text="5", command=lambda: button_click("5"))
b10.grid(row=4, column=1, padx=5, pady=5, sticky="nsew")

b11 = Button(text="6", command=lambda: button_click("6"))
b11.grid(row=4, column=2, padx=5, pady=5, sticky="nsew")

b12 = Button(text="*", command=lambda: button_click("*"))
b12.grid(row=4, column=3, padx=5, pady=5, sticky="nsew")

b13 = Button(text="1", command=lambda: button_click("1"))
b13.grid(row=5, column=0, padx=5, pady=5, sticky="nsew")

b14 = Button(text="2", command=lambda: button_click("2"))
b14.grid(row=5, column=1, padx=5, pady=5, sticky="nsew")

b15 = Button(text="3", command=lambda: button_click("3"))
b15.grid(row=5, column=2, padx=5, pady=5, sticky="nsew")

b16 = Button(text="-", command=lambda: button_click("-"))
b16.grid(row=5, column=3, padx=5, pady=5, sticky="nsew")

b17 = Button(text="%", command=calculate_percentage)
b17.grid(row=6, column=0, padx=5, pady=5, sticky="nsew")

b18 = Button(text="0", command=lambda: button_click("0"))
b18.grid(row=6, column=1, padx=5, pady=5, sticky="nsew")

b19 = Button(text="+", command=lambda: button_click("+"))
b19.grid(row=6, column=2, padx=5, pady=5, sticky="nsew")

b20 = Button(text="=", command=calculate_result)
b20.grid(row=6, column=3, padx=5, pady=5, sticky="nsew")

for j in range(2, 7):
    window.rowconfigure(j, weight=1)

window.mainloop()
