# Write a program to count the number of digits, alphabets and special characters in a string.
text = input("Enter a string: ")
digits = sum(1 for c in text if c.isdigit())
alphabets = sum(1 for c in text if c.isalpha())
special = len(text) - digits - alphabets
print("Digits:", digits)
print("Alphabets:", alphabets)
print("Special characters:", special)
