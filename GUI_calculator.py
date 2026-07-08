import tkinter as tk

# Function to update the display or gui
def press(key):
    entry_var.set(entry_var.get() + str(key))

# Function to calculate the result
def calculate():
    try:
        result = str(eval(entry_var.get()))
        entry_var.set(result)
    except Exception:
        entry_var.set("Error found here")

# Function to clear the display
def clear():
    entry_var.set("")

# Create the main window
root = tk.Tk()
root.title("Python Calculator")
root.geometry("320x450")
root.resizable(False, False)

entry_var = tk.StringVar()

# Display
entry = tk.Entry(
    root,
    textvariable=entry_var,
    font=("Arial", 24),
    justify="right",
    bd=10
)
entry.pack(fill="both", padx=10, pady=10)

# Button layout
buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"],
]

frame = tk.Frame(root)
frame.pack(expand=True, fill="both")

for row in buttons:
    row_frame = tk.Frame(frame)
    row_frame.pack(expand=True, fill="both")

    for button in row:
        if button == "=":
            cmd = calculate
        else:
            cmd = lambda x=button: press(x)

        tk.Button(
            row_frame,
            text=button,
            font=("Arial", 18),
            command=cmd
        ).pack(side="left", expand=True, fill="both", padx=2, pady=2)

# Clear button
tk.Button(
    root,
    text="Clear",
    font=("Arial", 18),
    command=clear,
    bg="tomato",
    fg="white"
).pack(fill="both", padx=10, pady=10)

root.mainloop()
