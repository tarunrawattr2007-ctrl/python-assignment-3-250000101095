# Write a program to create two sets and perform union, intersection, difference and symmetric difference operations.
first = {int(x) for x in input("Enter first set elements: ").split()}
second = {int(x) for x in input("Enter second set elements: ").split()}
print("Union:", first | second)
print("Intersection:", first & second)
print("Difference (first - second):", first - second)
print("Symmetric difference:", first ^ second)
