import csv

def load_data():
    with open("data/paging.csv", newline="") as csvfile:
        reader = csv.reader(csvfile)
        pages = []
        next(reader)
        for row in reader:
            page = int(row[1])
            pages.append(page)

    return pages

def fifo(frames_amount):
    pages = load_data()
    frames = []
    page_faults = 0

    for page in pages:
        if page not in frames:
            page_faults += 1
            if len(frames) >= frames_amount:
                frames.pop(0)
            frames.append(page)

    return page_faults

def lru(frames_amount):
    pages = load_data()
    frames = []
    page_faults = 0

    for page in pages:
        if page not in frames:
            page_faults += 1
            if len(frames) >= frames_amount:
                frames.pop(0)
            frames.append(page)
        else:
            frames.remove(page)
            frames.append(page)

    return page_faults