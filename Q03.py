# Write a program to count vowels and consonants separately in a string.
text = input("Enter a string: ")
vowels = sum(1 for c in text if c in "aeiouAEIOU")
consonants = sum(1 for c in text if c.isalpha() and c not in "aeiouAEIOU")
print("Vowels:", vowels)
print("Consonants:", consonants)
