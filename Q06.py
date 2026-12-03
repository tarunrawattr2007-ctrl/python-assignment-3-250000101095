# Write a program to count uppercase and lowercase characters in a string.
text = input("Enter a string: ")
print("Uppercase:", sum(1 for c in text if c.isupper()))
print("Lowercase:", sum(1 for c in text if c.islower()))
