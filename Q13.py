# Write a program to check whether a given string starts and ends with a particular character.
text = input("Enter a string: ")
char = input("Enter a character: ")
if len(char) == 1 and text.startswith(char) and text.endswith(char):
    print("String starts and ends with the character")
else:
    print("Condition not satisfied")
