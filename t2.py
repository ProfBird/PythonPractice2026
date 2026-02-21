# Write a function that analyze_string(s) that takes a string and prints:
# 1. The string in title case.
# 2. The number of vowels in the string.
# 3. The string reversed.
# 4. Whether the string is a palindrome (reads the same forwards and backwards, ignoring case and spaces).

def analyze_string(s):
    s_lower = s.lower()
    print(s_lower)
    print(sum(s_lower.count(v) for v in 'aeiou'))
    print(s[::-1])
    print("This is a palindrome" if s_lower == s_lower[::-1] else "This is not a palindrome")
    
analyze_string("Hannah")
# analyze_string("You're a good man Charlie Brown!")

# The code to count the vowels uses a "generator expression"
# for v in 'aeiou' generates each vowel consecutively
# The one line of code is equivalent to:
# total = 0
# for v in "aeiou":
#     total += s_lower.count(v)