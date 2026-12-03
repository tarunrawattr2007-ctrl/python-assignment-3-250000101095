# Write a program to find the index of a specified element in a list.
numbers = [int(x) for x in input("Enter list elements: ").split()]
element = int(input("Element to find: "))
if element in numbers:
    print("Index:", numbers.index(element))
else:
    print("Element not found")
