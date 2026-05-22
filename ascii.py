char = (input("Enter a character of the latin lexicon: "))
try:
    str(char)
    print("The ASCII value of", char, "is", ord(char))
except TypeError:
    print("Invalid input. Please enter a single character of the latin lexicon.")