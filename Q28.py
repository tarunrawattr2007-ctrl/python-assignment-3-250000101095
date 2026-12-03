# Write a program to find the largest and smallest elements in a list.
numbers = [int(x) for x in input("Enter numbers: ").split()]
if numbers:
    print("Largest:", max(numbers))
    print("Smallest:", min(numbers))
else:
    print("The list is empty")
