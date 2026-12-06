from helpers.helpers_day04 import sum_instructions, instructions_in_long_barcode, conflict_free_at_pattern_length

with open("../input/input_day04.txt") as f:
    data = f.read()

res = sum_instructions(data)
print("Solution: Day 04, Part 1: Separate barcodes")
print(f"The minimum number of necessary instructions is {res}")
print()

res2 = instructions_in_long_barcode(data)
print("Solution: Day 04, Part 2: Separate barcodes")
print(f"The minimum number of necessary instructions is {res2}")
print()



