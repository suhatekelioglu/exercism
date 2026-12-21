def _translate_word(word: str) -> str:
    vowels = {"a", "e", "i", "o", "u"}

    if word.startswith(("a", "e", "i", "o", "u", "xr", "yt")):
        return word + "ay"

    for index, char in enumerate(word):
        if char == "u" and index > 0 and word[index - 1] == "q":
            return word[index + 1 :] + word[: index + 1] + "ay"
        if char in vowels or (char == "y" and index > 0):
            return word[index:] + word[:index] + "ay"

    return word + "ay"


def translate(text: str) -> str:
    words = text.lower().split()
    return " ".join(_translate_word(word) for word in words)
            


    
 