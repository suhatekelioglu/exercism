def is_pangram(sentence):
    cumle = sentence.lower()

    babus = set(cumle)

    if set("abcdefghijklmnopqrstuvwxyz") <= babus:
        return True

    else:
        return False
        
    