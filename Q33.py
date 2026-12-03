# Write a program to delete an element from a list using the remove() method.
numbers = [int(x) for x in input("Enter list elements: ").split()]
element = int(input("Element to remove: "))
if element in numbers:
    numbers.remove(element)
    print("Updated list:", numbers)
else:
    print("Element not found")
