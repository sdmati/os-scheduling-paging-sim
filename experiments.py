import tkinter as tk
from generator import *

def start_simulation():
    print(entry_amount.get())
    return 0

root = tk.Tk()
root.title("Simulation")
root.geometry("500x500")

tk.Label(root, text="Welcome!").pack(pady=(15,5))
entry_amount = tk.Entry(root)
entry_amount.insert(0, "100")
entry_amount.pack(pady=(15,5))

tk.Button(root, text="start", command=start_simulation).pack(pady=(15,5))

root.mainloop()