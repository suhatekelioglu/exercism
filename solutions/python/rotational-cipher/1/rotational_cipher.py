def rotate(text, key):


    sonuc = ""
    sıra = "abcdefghijklmnopqrstuvwxyz"

    for a in text:
        if a.islower():
            idx = sıra.index(a)
            yeni_idx = (idx + key) % 26
            sonuc += sıra[yeni_idx]
        elif a.isupper():
            idx = sıra.index(a.lower())
            yeni_idx = (idx + key) % 26
            sonuc += sıra[yeni_idx].upper()
        else:
            sonuc += a

    return sonuc
        