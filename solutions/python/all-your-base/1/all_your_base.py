def rebase(input_base, digits, output_base):


     
                 



    
    if input_base < 2:
        raise ValueError("input base must be >= 2")
    if output_base < 2:
        raise ValueError("output base must be >= 2")
    for d in digits:
        if d < 0 or d >= input_base:
            raise ValueError("all digits must satisfy 0 <= d < input base")
    total = 0
    for d in digits:
        total = total * input_base +d

    if total == 0:
        return [0]
    digits_out = []
    while total > 0:
            
             digits_out.append(total % output_base) 
             total //= output_base
    return digits_out[::-1]
    
    
