import tkinter as tk

root = tk.Tk()
root.title("Simple Calculator")
root.geometry("320x420")
root.resizable(False, False)
root.configure(bg="#222222")

# Calculator Display
display = tk.Entry(
    root,
    font=("Arial", 28),
    bg="#333333",
    fg="white",
    justify="right",
    border=0,
)
display.pack(fill="both", ipadx=8, ipady=15, padx=10, pady=15)

# Functions
def on_click(char):
    display.insert(tk.END, char)

def clear():
    display.delete(0, tk.END)

def calculate():
    try:
        result = eval(display.get())
        display.delete(0, tk.END)
        display.insert(0, str(result))
    except Exception:
        display.delete(0, tk.END)
        display.insert(0, "Error")

# Button Grid
buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["C", "0", "=", "+"],
]

frame = tk.Frame(root, bg="#222222")
frame.pack(expand=True, fill="both", padx=10, pady=(0, 10))

for r, row in enumerate(buttons):
    frame.rowconfigure(r, weight=1)
    for c, char in enumerate(row):
        frame.columnconfigure(c, weight=1)
        if char == "=":
            cmd = calculate
            bg_color = "#ff9500"
        elif char == "C":
            cmd = clear
            bg_color = "#555555"
        else:
            cmd = lambda ch=char: on_click(ch)
            bg_color = "#444444"

        tk.Button(
            frame,
            text=char,
            font=("Arial", 18),
            bg=bg_color,
            fg="white",
            border=0,
            command=cmd,
        ).grid(row=r, column=c, sticky="nsew", padx=3, pady=3)

root.mainloop()