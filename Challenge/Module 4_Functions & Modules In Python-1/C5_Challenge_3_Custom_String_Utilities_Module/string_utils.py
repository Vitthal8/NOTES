def reverse_string(s):
    return s[::-1]
def is_palindrome(s):
    clean_s = s.lower()
    rev_s = reverse_string(clean_s)
    return clean_s == rev_s
def count_words(s):
    words = s.split()
    return len(words)

