# Write a program to demonstrate list slicing with different index ranges.
numbers = [int(x) for x in input("Enter list elements: ").split()]
print("First three:", numbers[:3])
print("Index 2 to 5:", numbers[2:6])
print("From index 2:", numbers[2:])
print("Last three:", numbers[-3:])
print("Every second element:", numbers[::2])
