# Write a program to remove duplicate elements from a list.
numbers = [int(x) for x in input("Enter numbers: ").split()]
print("Without duplicates:", list(dict.fromkeys(numbers)))
