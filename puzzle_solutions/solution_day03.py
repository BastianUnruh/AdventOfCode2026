from helpers.helpers_day03 import make_matrix, is_tree, square_count

with open ("../input/input_day03.txt") as f:

    data = f.read()

solution = square_count(data)
print("Solution (Day 3, Part 1):")
print(f"The map contains {solution} squares.")
