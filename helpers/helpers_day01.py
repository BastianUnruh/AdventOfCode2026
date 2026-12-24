from typing import Literal

# makes a dictionary from the input data, with the key being the ID,
# and the value being its count.
# Then, sorts the dictionary from least to most common ID.
# Takes str, returns dictionary
def make_sorted_count_dict_from_data(data: str):
    if data != "":
        data_list = data.splitlines()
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
        return count_dict
    else:
        return {}

# multiplies either the 3 least common, or the 3 most common, IDs
# in a dictionary containing the ID as key and the count as value.
# Mode can be set with literal "least" or "most"
# Takes a dictionary and literal
# Returns the result of the multiplication (int)
def multiply_three(count_dict, mode:Literal["least", "most"]):
    if mode == "most":
        #Multiply 3 most common IDs
        largest = list(count_dict.items())[-3:]
        ids1 = [n[0] for n in largest]

        mul_largest = 1
        for n in ids1:
            mul_largest = n * mul_largest
        return mul_largest
    elif mode == "least":
        #Multiply 3 least common IDs
        smallest = list(count_dict.items())[:3]
        ids2 = [n[0] for n in smallest]

        mul_smallest = 1
        for n in ids2:
            mul_smallest = n * mul_smallest
        return mul_smallest

# takes the input data and literal "most" or "least". Returns the solution of
# the entire puzzle ("most" is the mode for part 1, meaning the 3 most common
# IDs are multiplied)
def solve_multiplication(data, mode:Literal["least", "most"]):
    count_d = make_sorted_count_dict_from_data(data)
    if mode == "least":
        res = multiply_three(count_d, "least")
    else:
        res = multiply_three(count_d, "most")

    return res

# checks whether the input data file is appropriate for the puzzle:
# Each line containing an integer
def day1_correct_file(data: str):
    data_list = data.splitlines()
    if not data_list:
        return False

    count_correct = 0
    for i in range(len(data_list)):
        if data_list[i].isdigit():
            count_correct += 1
        else:
            continue
    return count_correct == len(data_list)

