import matplotlib.pyplot as diagrammet

def show_histogram(data):
    diagrammet.pyplot.hist(data, bins=20)
    
    diagrammet.pyplot.title("Speltimmar per vecka")
    diagrammet.xlabel("Timmar")
    diagrammet.ylabel("Antal personer")
   
    diagrammet.show()