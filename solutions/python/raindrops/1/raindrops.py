def convert(number):


    kelime = ""

    
    if number % 3 == 0:
          kelime   += "Pling"
        

    if number % 5 == 0:
          kelime   += "Plang"

    if number % 7 == 0:
           kelime  += "Plong"


    if not  kelime.endswith("g"):
        return str(number)

    return kelime