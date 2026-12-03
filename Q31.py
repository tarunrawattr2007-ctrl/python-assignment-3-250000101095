# Write a program to insert an element at a specified position in a list.
numbers = [int(x) for x in input("Enter list elements: ").split()]
element = int(input("Element to insert: "))
position = int(input("Index position: "))
if 0 <= position <= len(numbers):
    numbers.insert(position, element)
    print("Updated list:", numbers)
else:
    print("Invalid position")
