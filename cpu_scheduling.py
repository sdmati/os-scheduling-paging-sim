import csv

def load_processes():
    with open("scheduling.csv", newline="") as csvfile:
        reader = csv.reader(csvfile)
        processes = []
        next(reader)
        for row in reader:
            id = int(row[0])
            arrival_time = int(row[1])
            duration_time = int(row[2])

            processes.append({"id": id,"arrival_time": arrival_time, "duration_time": duration_time})

    return sorted(processes, key=lambda x: x["arrival_time"])

def fcfs():
    processes = load_processes()
    time = 0
    waiting_times = []
    processing_times = []

    for p in processes:
        if time < p["arrival_time"]:
            time = p["arrival_time"]

        waiting_times.append(time - p["arrival_time"])
        time += p["duration_time"]
        processing_times.append(time - p["arrival_time"])

    avg_waiting_time = sum(waiting_times) / len(processes)
    avg_processing_time = sum(processing_times) / len(processes)

    return avg_waiting_time, avg_processing_time

def sjf():
    processes = load_processes()

    time = 0
    counter = 0
    stop_by = len(processes)

    waiting_times = []
    processing_times = []

    queue = []

    while len(queue) > 0 or counter < stop_by:

        while counter < stop_by and processes[counter]["arrival_time"] <= time:
            queue.append(processes[counter])
            counter += 1

        if len(queue) > 0:
            queue.sort(key=lambda x: x["duration_time"])
            current = queue.pop(0)

            waiting_times.append(time - current["arrival_time"])
            time += current["duration_time"]
            processing_times.append(time - current["arrival_time"])
        else:
            time = processes[counter]["arrival_time"]

    avg_waiting_time = sum(waiting_times) / len(processes)
    avg_processing_time = sum(processing_times) / len(processes)

    return avg_waiting_time, avg_processing_time