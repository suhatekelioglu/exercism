def is_armstrong_number(number):


    digits =  str(number)

    üs = len(digits)


    
    count  = 0

    for a in digits: 

        count += int(a) ** üs

    if count == number:
        return True

    else: 
        return False