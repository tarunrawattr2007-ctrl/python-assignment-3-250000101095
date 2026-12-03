# Write a program to find common elements between two lists.
first = [int(x) for x in input("Enter first list: ").split()]
second = [int(x) for x in input("Enter second list: ").split()]
common = list(dict.fromkeys(x for x in first if x in second))
print("Common elements:", common)
