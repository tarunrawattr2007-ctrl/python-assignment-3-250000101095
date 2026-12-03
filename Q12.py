# Write a program to find the first and last occurrence of a character using string methods.
text = input("Enter a string: ")
char = input("Enter a character: ")
first = text.find(char)
last = text.rfind(char)
if first == -1:
    print("Character not found")
else:
    print("First occurrence:", first)
    print("Last occurrence:", last)
