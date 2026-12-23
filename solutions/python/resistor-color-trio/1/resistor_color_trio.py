def label(colors):
    renkler = ["black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "white"]

    count = 0

    count += ((renkler.index(colors[0]) * 10) + renkler.index(colors[1])) * (10 ** (renkler.index(colors[2]))) 

    
    if count >= 1_000_000_000:
        return  str(count // 1_000_000_000) + " gigaohms"
    elif count >= 1_000_000 and count < 1_000_000_000:
        return str(count // 1_000_000) + " megaohms"
    if count >= 1_000 and count < 1_000_000:
        return str(count // 1_000) + " kiloohms"
    else:
        return str(count) + " ohms"