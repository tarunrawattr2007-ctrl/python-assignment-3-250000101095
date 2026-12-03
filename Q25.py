# Write a program to check whether two strings are equal, ignoring their case.
first = input("Enter first string: ")
second = input("Enter second string: ")
print("Equal ignoring case" if first.casefold() == second.casefold() else "Not equal")
