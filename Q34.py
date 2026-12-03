# Write a program to delete an element from a specified index using pop().
numbers = [int(x) for x in input("Enter list elements: ").split()]
index = int(input("Index to remove: "))
if -len(numbers) <= index < len(numbers):
    print("Removed:", numbers.pop(index))
    print("Updated list:", numbers)
else:
    print("Invalid index")
