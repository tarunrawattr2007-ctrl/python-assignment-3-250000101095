# Write a program to reverse a string without using built-in reverse functions.
text = input("Enter a string: ")
result = ""
for char in text:
    result = char + result
print("Reversed string:", result)
