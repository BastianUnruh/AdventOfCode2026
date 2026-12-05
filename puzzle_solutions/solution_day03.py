from helpers.helpers_day03 import make_matrix, is_tree, square_count, get_ninety_degree_square, count_all_squares

with open ("../input/input_day03.txt") as f:

    data = f.read()

solution = square_count(data)
print("Solution (Day 3, Part 1):")
print(f"The map contains {solution} squares (Not including rotated ones.)")

solution2 = count_all_squares(data)
print("Solution (Day 3, Part 2):")
print(f"The map contains {solution2} squares (Including rotated ones.)")

