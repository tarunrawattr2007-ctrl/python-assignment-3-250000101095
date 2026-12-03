# Write a program to copy one list into another and demonstrate the difference between copy() and direct assignment.
original = [int(x) for x in input("Enter list elements: ").split()]
copied = original.copy()
assigned = original
print("Original:", original)
print("copy():", copied)
print("Direct assignment:", assigned)
original.append(999)
print("After appending 999 to original:")
print("Original:", original)
print("Copied list:", copied)
print("Assigned list:", assigned)
