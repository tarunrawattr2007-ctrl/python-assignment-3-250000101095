# Write a program to access the first, last and middle elements of a list.
numbers = [int(x) for x in input("Enter list elements: ").split()]
if numbers:
    print("First:", numbers[0])
    print("Last:", numbers[-1])
    print("Middle:", numbers[len(numbers) // 2])
else:
    print("The list is empty")
