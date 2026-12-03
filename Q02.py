# Write a program to count the number of vowels in a given string.
text = input("Enter a string: ")
print("Number of vowels:", sum(1 for c in text if c in "aeiouAEIOU"))
