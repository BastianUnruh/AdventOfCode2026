from helpers.helpers_day01 import multiply_three

# Day 1: Multiply 3 most common, and 3 least common, IDs in ID list

# Get Data
with open("../input/input_day01.txt") as f:
    data = f.read()

data_list = data.split("\n")
data_list = [int(n) for n in data_list]

# Count instances of IDs in dictionary
count_dict = {}
for n in data_list:
    if n in count_dict.keys():
        count_dict[n] += 1
    else:
        count_dict[n] = 1

# sort from least to most common
count_dict = dict(sorted(count_dict.items(), key=lambda x: x[1]))

res_most = multiply_three(count_dict, "most")
res_least = multiply_three(count_dict, "least")

#print results
print("Results: ")
print("1) 3 most common IDs multiplied together: ")
print(res_most)
print()
print("2) 3 least common IDs multiplied together: ")
print(res_least)