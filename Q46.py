# Write a program to create a tuple and access its elements using positive and negative indexing.
items = tuple(input("Enter tuple elements separated by spaces: ").split())
if items:
    print("Tuple:", items)
    print("First (positive index):", items[0])
    print("Last (negative index):", items[-1])
else:
    print("The tuple is empty")
