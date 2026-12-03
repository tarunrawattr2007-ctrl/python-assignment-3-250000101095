# Write a program to count the frequency of a given element in a list.
numbers = [int(x) for x in input("Enter list elements: ").split()]
element = int(input("Element to count: "))
print("Frequency:", numbers.count(element))
