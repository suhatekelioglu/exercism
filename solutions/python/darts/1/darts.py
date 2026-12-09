def score(x, y):


    a = x ** 2
    b = y ** 2

    if (a+b) ** 0.5 <= 1:
        return 10
    elif (a+b) ** 0.5 >= 1 and (a+b) ** 0.5 <= 5:
        return 5
    elif (a+b) ** 0.5 >5 and (a+b) ** 0.5 <= 10:
        return 1
    elif (a+b) ** 0.5 > 10:
        return 0