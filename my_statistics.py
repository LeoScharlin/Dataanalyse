import numpy as np

def analyze_data(data):
    mean = np.mean(data)
    median = np.median(data)

    values, counts = np.unique(data, return_counts=True)
    mode = values[counts== counts.max()]

    return mean, median, mode