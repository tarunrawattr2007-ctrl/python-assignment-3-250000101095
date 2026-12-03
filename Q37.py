# Write a program to find the second-largest element in a list.
numbers = [int(x) for x in input("Enter numbers: ").split()]
unique = sorted(set(numbers), reverse=True)
if len(unique) >= 2:
    print("Second-largest element:", unique[1])
else:
    print("Second-largest distinct element does not exist")
