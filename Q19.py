# Write a program to count the frequency of each character in a string.
text = input("Enter a string: ")
frequency = {}
for char in text:
    frequency[char] = frequency.get(char, 0) + 1
for char, count in frequency.items():
    print(repr(char), ":", count)
