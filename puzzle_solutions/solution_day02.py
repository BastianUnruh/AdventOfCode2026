from helpers.helpers_day02 import path_distance, rearrange

# Day 2:
# Part 1: Calculate the total robot path length based on given color pattern

# Reading input file
with open("../input/input_day02.txt") as f:
    path = f.read()
    path = path.strip()

    # Puzzle instructions: Starting at a red waypoint
    path = "r"+path


pathDist = path_distance(path)
print("Result (Part 1): Total path length")
print(pathDist)

# Part 2: Rearrange path and give its length:
rearranged_path = rearrange(path)
pathDist2 = path_distance(rearranged_path)
print("Result (Part 2): Total length of rearranged path")
print(pathDist2)





