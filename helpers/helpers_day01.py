from typing import Literal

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