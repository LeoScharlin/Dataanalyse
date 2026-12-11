import matplotlib.pyplot as plt

def show_histogram(data):
    plt.hist(data, bins=20)
    
    plt.title("Speltimmar per vecka")
    plt.xlabel("Timmar")
    plt.ylabel("Antal personer")
   
    plt.show()
