# Write a program to count the occurrences of a given element in a tuple using count().
items = tuple(input("Enter tuple elements: ").split())
element = input("Element to count: ")
print("Occurrences:", items.count(element))
