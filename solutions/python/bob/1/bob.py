def response(hey_bob):

    suha = hey_bob.strip()

    
      


    if suha.isupper() and suha.endswith("?"):
        return "Calm down, I know what I'm doing!"




 
    if not suha:
        return "Fine. Be that way!"

   

    elif suha.endswith("?"):
        return "Sure."


    elif suha.isupper():
        return "Whoa, chill out!"


    else:
        return "Whatever."