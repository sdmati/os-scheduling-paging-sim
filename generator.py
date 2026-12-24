import os
import numpy as np
from numpy import arange

def scheduling_generator(amount):
    arrival_time = np.random.randint(0, 100, size = amount)
    duration_time = np.random.randint(1, 20, size = amount)
    ids = arange(0, amount)
    data = np.column_stack((ids, arrival_time, duration_time))
    os.makedirs('data', exist_ok=True)
    np.savetxt('data/scheduling.csv', data, delimiter=',', fmt="%d", header="id,arrival_time,duration_time", comments="")


def paging_generator(amount):
    pages = np.random.randint(0, 20, size = amount)
    ids = arange(0, amount)

    data = np.column_stack((ids, pages))
    os.makedirs('data', exist_ok=True)
    np.savetxt('data/paging.csv', data, delimiter=',', fmt="%d", header="id,pages", comments="")