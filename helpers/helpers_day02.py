# Numerical 'Distances between colors' logic: "r", "o", "y", "g", "b", "v"
from typing import Literal

#prepares the path from input data. Since it has to start from red,
# a "r" is added at the start.
def prepare_path(data):
    prepped_data = "r"+data.strip()
    return prepped_data

# calculates the difference between 2 integers
def calculate_diff(first, second):
    # takes integers (should be 0-5)

    if first < second:
        # i.e. first color comes before second, such as "r" -> "y"
        diff = second - first
    elif first == second:
        # need to go to next instance of the same color ("r" -> "r"), 6 away
        diff = 6
    elif first > second:
        # i.e. first color comes after second, such as "y" -> "r"
        # Thus one has to calculate a "wrap-around": Next instance of r in
        # the following repeat of the pattern
        neg = second - first
        diff = 6 + neg
    else:
        print("Not a number")
    return diff

# calculates the distance between 2 colors
# takes 1-letter strings ("r", "o", and so on)
def single_distance(start:Literal["r", "o", "y", "g", "b", "v"], end:Literal["r", "o", "y", "g", "b", "v"]):
    # All color combinations and their distances in a lookup dictionary
    colors = ["r", "o", "y", "g", "b", "v"]
    color_combs = []
    dists = []
    for i in range(len(colors)):
        c1 = colors[i]

        for j in range(len(colors)):
            c2 = colors[j]

            comb = c1+c2
            dist = calculate_diff(i, j)
            dists.append(dist)
            color_combs.append(comb)

    lookup = dict(zip(color_combs, dists))

    # build color combination from input values and look up
    pair = start+end
    dist_result = lookup.get(pair)
    return dist_result

# for each step, calculate the distance, and create total sum
def path_distance(data, mode:Literal["default", "rearrange"]):
    if mode == "default":
        path = prepare_path(data)
    elif mode == "rearrange":
        path = rearrange(prepare_path(data))

    sum_dist = 0
    for i in range(len(path)-1):
        start = path[i]
        end = path[i+1]


        singleDist = single_distance(start, end)
        sum_dist = sum_dist + singleDist
    return sum_dist

# returns a dictionary with keys 1-6, representing distances of current
# color to other colors, and the corresponding color to that rank.
def colorRanks(color:Literal["r", "o", "y", "g", "b", "v"]):
    colors = ["r", "o", "y", "g", "b", "v"]
    colorRankKeys = []
    for color2 in colors:
        diff = single_distance(color, color2)
        colorRankKeys.append(diff)
    colorRankDict = dict(zip(colorRankKeys, colors))
    return colorRankDict


#finds available color with largest distance from current color
# goes from color that is farthest away, to color that is closest, to
# current color.
# Reduces count of that color occuring in path dictionary by 1
# Returns new dict and new color.
def find_color_with_largest_distance(dict, color:Literal["r", "o", "y", "g", "b", "v"]):
    colradi = colorRanks(color)
    ranks = [6, 5, 4, 3, 2, 1]
    for rank in ranks:
        if dict[colradi.get(rank)] >0:
            newColor = colradi.get(rank)
            dict[colradi.get(rank)] -=1
            return dict, newColor
        else:
            continue
    return None


#rearrange a path to maximum path length under the color distance rules.
def rearrange(path):
    if path == "":
        return ""

    startingColor = path[0]
    rest_of_path = path[1:]

    keys = ["r", "o", "y", "g", "b", "v"]
    counts = [rest_of_path.count(c) for c in "roygbv"]
    pathDict = dict(zip(keys, counts))

    newPath = startingColor

    for i in range(len(rest_of_path)):
        pathDict, startingColor = find_color_with_largest_distance(pathDict, startingColor)
        newPath = newPath+startingColor

    return newPath

# checks whether the input data file is appropriate for the puzzle:
# 1 line, containing only the characters r, o, y, g, b and v.
def day2_correct_file(data: str):
    data_list = data.splitlines()
    if not data_list:
        return False

    if len(data_list) == 1 and (all(c in "roygbv" for c in data_list[0])):
        return True
    else:
        return False