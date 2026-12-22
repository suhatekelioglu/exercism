def is_valid(isbn):
    cleaned = isbn.replace("-","")
    total = 0
    numbers = range(10,0,-1)
        
    if len(cleaned) != 10:
        return False
    if not (cleaned[9].isdigit() or cleaned[9] == "X"):
        return False
        
    for i , a in enumerate(cleaned):
            
            
        if a.isdigit():
            total += int(a) * (10 - i)
        elif a == "X" and i == 9:
            total += 10
        else:
            return False
    if total % 11 == 0:
        return True
    return False
        
        
    
    
        
            
    
        
    
    
