def leap_year(year):

    if int(year) % 4 == 0 and int(year) % 100 != 0:
        return True

    elif int(year) % 4 == 0 and int(year) % 100 == 0 and int(year) % 400 != 0:
        return False

    if int(year) % 4 != 0:
        return False

    if int(year) % 4 == 0 and int(year) % 100 == 0 and int(year) % 400 == 0:
        return True