word = input("Enter a word: ")

vowels_Count = 0

vowels = "a,e,i,o,u"

for letter in word:
    if letter.lower() in vowels:
        vowels_Count += 1
print(f"The word '{word}' has {vowels_Count} vowels.'")