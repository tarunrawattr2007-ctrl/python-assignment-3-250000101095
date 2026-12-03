# Write a program to calculate the sum and average of all elements in a list.
numbers = [float(x) for x in input("Enter numbers: ").split()]
if numbers:
    print("Sum:", sum(numbers))
    print("Average:", sum(numbers) / len(numbers))
else:
    print("The list is empty")
