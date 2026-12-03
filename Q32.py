# Write a program to append five elements to an existing list.
numbers = [int(x) for x in input("Enter existing list elements: ").split()]
for i in range(5):
    numbers.append(int(input(f"Element {i + 1} to append: ")))
print("Updated list:", numbers)
