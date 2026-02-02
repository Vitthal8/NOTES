import string_utils

phrase = input("Enter a phrase: ")

reversed_phrase = string_utils.reverse_string(phrase)
is_palindrome = string_utils.is_palindrome(phrase)
word_count = string_utils.count_words(phrase)

print(reversed_phrase)
print(is_palindrome)
print(word_count)