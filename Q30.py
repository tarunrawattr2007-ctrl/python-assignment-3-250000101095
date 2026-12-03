# Write a program to count the number of even and odd elements in a list.
numbers = [int(x) for x in input("Enter integers: ").split()]
even = sum(1 for x in numbers if x % 2 == 0)
print("Even elements:", even)
print("Odd elements:", len(numbers) - even)
