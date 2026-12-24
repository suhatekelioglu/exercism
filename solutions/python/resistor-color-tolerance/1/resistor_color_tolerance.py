def label_decoder(colors):
    renkler = ["black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "white"]


    kral = {"grey":"±0.05%", "violet":"±0.1%","blue":"±0.25%","green": "±0.5%","brown": "±1%", "red": "±2%", "gold": "±5%", "silver": "±10%"}


    count = 0
    


    if len(colors) == 1:
        return str(renkler.index(colors[0])) + " ohms"
        
    if len(colors) == 4:
    
        babus = ((renkler.index(colors[0]) * 10) + renkler.index(colors[1])) * (10 ** renkler.index(colors[2]))
        amk = kral[colors[-1].lower()]

        
        count += babus 
       
    if len(colors) == 5:
        amk = kral[colors[-1].lower()]

        babuska = (renkler.index(colors[0]) * 100 + renkler.index(colors[1]) * 10 + renkler.index(colors[2])) * (10 ** renkler.index(colors[3]))

        amk = kral[colors[-1].lower()]
        count += babuska
        
        
    if count >= 1_000_000_000:
        val_1 = str(count / 1_000_000_000).rstrip("0").rstrip(".")
        return val_1 + " gigaohms " + amk
    if count < 1_000_000_000 and count >= 1_000_000:
        val_2 = str(count / 1_000_000).rstrip("0").rstrip(".")
        return val_2 + " megaohms " + amk
    if count < 1_000_000 and count >= 1_000:
        val_3 = str(count / 1_000).rstrip("0").rstrip(".")
        return val_3 + " kiloohms " + amk
    return str(count) + " ohms " + amk

    


            

    
