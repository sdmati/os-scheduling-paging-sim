import os
import tkinter as tk
import numpy as np
from tkinter import messagebox
import cpu_scheduling, generator, page_replacement

def scheduling_sim(amount, runs):
    fcfs_results = []
    sjf_results = []
    for i in range(runs):
        generator.scheduling_generator(amount)
        fcfs_results.append(cpu_scheduling.fcfs())
        sjf_results.append(cpu_scheduling.sjf())

    os.makedirs('results', exist_ok=True)
    np.savetxt('results/fcfs_results.csv', fcfs_results, delimiter=',', fmt="%.2f", header="avg_waiting_time, avg_processing_time", comments="")
    np.savetxt('results/sjf_results.csv', sjf_results, delimiter=',', fmt="%.2f", header="avg_waiting_time, avg_processing_time", comments="")

def page_replacement_sim(amount, runs):
    fifo_results = []
    lru_results = []

    frame_amount = [3, 5, 7]

    for i in range(runs):
        generator.paging_generator(amount)
        fifo_results.append([page_replacement.fifo(f) for f in frame_amount])
        lru_results.append([page_replacement.lru(f) for f in frame_amount])

    os.makedirs('results', exist_ok=True)
    np.savetxt('results/fifo_results.csv', fifo_results, delimiter=',', fmt="%.2f", header="R=3, R=5, R=7", comments="")
    np.savetxt('results/lru_results.csv', lru_results, delimiter=',', fmt="%.2f", header="R=3, R=5, R=7", comments="")

def main():

    def start_simulation():
        try:
            scheduling_amount = int(scheduling_amount_entry.get())
            scheduling_runs = int(scheduling_runs_entry.get())
            scheduling_sim(scheduling_amount, scheduling_runs)

            paging_amount = int(paging_amount_entry.get())
            paging_runs = int(paging_runs_entry.get())
            page_replacement_sim(paging_amount, paging_runs)


        except ValueError:
            messagebox.showerror("Error", "Please enter an integer")
            return False


    root = tk.Tk()
    root.title("Simulation")
    root.geometry("700x500")

    tk.Label(root, text="CPU Scheduling").pack(pady=(15,5))

    scheduling_amount_frame = tk.Frame(root)
    scheduling_amount_frame.pack(pady=5)
    tk.Label(scheduling_amount_frame, text="Amount:").pack(side="left", padx=(0, 5))
    scheduling_amount_entry = tk.Entry(scheduling_amount_frame)
    scheduling_amount_entry.insert(0, "100")
    scheduling_amount_entry.pack(pady=(15,5))

    scheduling_runs_frame = tk.Frame(root)
    scheduling_runs_frame.pack(pady=5)
    tk.Label(scheduling_runs_frame, text="Runs:").pack(side="left", padx=(0, 5))
    scheduling_runs_entry = tk.Entry(scheduling_runs_frame)
    scheduling_runs_entry.insert(0, "100")
    scheduling_runs_entry.pack(pady=(15,5))


    tk.Label(root, text="Page replacement").pack(pady=(15,5))

    paging_amount_frame = tk.Frame(root)
    paging_amount_frame.pack(pady=5)
    tk.Label(paging_amount_frame, text="Amount:").pack(side="left", padx=(0, 5))
    paging_amount_entry = tk.Entry(paging_amount_frame)
    paging_amount_entry.insert(0, "100")
    paging_amount_entry.pack(pady=(15,5))

    paging_runs_frame = tk.Frame(root)
    paging_runs_frame.pack(pady=5)
    tk.Label(paging_runs_frame, text="Runs:").pack(side="left", padx=(0, 5))
    paging_runs_entry = tk.Entry(paging_runs_frame)
    paging_runs_entry.insert(0, "100")
    paging_runs_entry.pack(pady=(15,5))

    tk.Button(root, text="start", command=start_simulation).pack(pady=(15,5))
    result_label = tk.Label(root, text="", justify="left")
    result_label.pack(pady=15)

    root.mainloop()

if __name__ == "__main__":
    main()