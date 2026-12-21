import tkinter as tk
from tkinter import messagebox

import generator
from generator import *

import cpu_scheduling
from cpu_scheduling import *

def start_simulation():
    try:
        scheduling_amount = int(scheduling_entry.get())
        paging_amount = int(paging_entry.get())

        generator.scheduling_generator(scheduling_amount)
        generator.paging_generator(paging_amount)

        fcfs_wait, fcfs_proc = cpu_scheduling.fcfs()
        sjf_wait, sjf_proc = cpu_scheduling.sjf()

        wynik = (
            f"FCFS -> śr. czekanie: {fcfs_wait:.2f}, śr. cykl: {fcfs_proc:.2f}\n"
            f"SJF  -> śr. czekanie: {sjf_wait:.2f}, śr. cykl: {sjf_proc:.2f}"
        )
        result_label.config(text=wynik)

    except ValueError:
        messagebox.showerror("Error", "Please enter an integer")
        return False

root = tk.Tk()
root.title("Simulation")
root.geometry("700x500")

tk.Label(root, text="Process scheduling").pack(pady=(15,5))
scheduling_entry = tk.Entry(root)
scheduling_entry.insert(0, "100")
scheduling_entry.pack(pady=(15,5))

tk.Label(root, text="Paging").pack(pady=(15,5))
paging_entry = tk.Entry(root)
paging_entry.insert(0, "100")
paging_entry.pack(pady=(15,5))

tk.Button(root, text="start", command=start_simulation).pack(pady=(15,5))
result_label = tk.Label(root, text="", justify="left")
result_label.pack(pady=15)


root.mainloop()