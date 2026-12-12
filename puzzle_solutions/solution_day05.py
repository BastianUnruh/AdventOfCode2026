from helpers.helpers_day05 import sum_of_reachable_numbers

with open("../input/input_day05.txt") as f:
    data = f.read()

res = sum_of_reachable_numbers(data, "3gen")
res2 = sum_of_reachable_numbers(data, "4dig")

print("Solution, Day 05, Part 1")
print("Sum of all numbers reachable by at most 3 button presses: ")
print(res)
print()
print("Solution, Day 05, Part 2")
print("Sum of all numbers under 5 digits in length, reachable with any number of button presses: ")
print(res2)