# Write a program to reverse a list using the built-in list method.
numbers = [int(x) for x in input("Enter numbers: ").split()]
numbers.reverse()
print("Reversed list:", numbers)
