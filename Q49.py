# Write a program to demonstrate tuple immutability and create a modified tuple using concatenation.
original = (10, 20, 30)
print("Original tuple:", original)
try:
    original[0] = 100
except TypeError:
    print("Tuples are immutable; elements cannot be changed.")
modified = (100,) + original[1:]
print("Modified tuple:", modified)
