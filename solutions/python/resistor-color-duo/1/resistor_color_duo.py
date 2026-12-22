def value(colors):
    
    renkler = ["black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "white"]
    total = 0

    total += (int(renkler.index(colors[0])) * 10) + int(renkler.index(colors[1]))
    
    return total