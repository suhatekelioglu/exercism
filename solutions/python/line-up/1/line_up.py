def line_up(name, number):

    sayı = str(number)

    suffix = "th"
    a = "st"
    b = "nd"
    c = "rd"
    
    if number % 100 in (11,12,13):
        return f"{name}, you are the {number}{suffix} customer we serve today. Thank you!"

    elif number % 10  == 1:
        return f"{name}, you are the {number}{a} customer we serve today. Thank you!"

    elif number % 10  == 2: 
        return f"{name}, you are the {number}{b} customer we serve today. Thank you!"

    elif number % 10  == 3:
        return f"{name}, you are the {number}{c} customer we serve today. Thank you!"

    else:
        return f"{name}, you are the {number}{suffix} customer we serve today. Thank you!"
        
        

    
    
        