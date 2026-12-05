from helpers.helpers_day01 import solve_multiplication

# Day 1: Multiply 3 most common, and 3 least common, IDs in ID list

# Get Data
with open("../input/input_day01.txt") as f:
    data = f.read()

res_most = solve_multiplication(data, "most")
res_least = solve_multiplication(data, "least")

#print results
print("Results: Day 1 Part 1: 3 most common IDs multiplied together: ")
print(res_most)
print()
print("Results: Day 1 Part 2: 3 least common IDs multiplied together: ")
print(res_least)