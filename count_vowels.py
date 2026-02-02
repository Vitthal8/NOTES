word = input("Enter a word: ").lower() # Get word and convert to lowercase immediately
vowel_count = 0
vowels = "aeiou" # Define the vowels we are looking for

for char in word:
    if char in vowels:
        vowel_count += 1
print(f"The word '{word}' has {vowel_count} vowels.")