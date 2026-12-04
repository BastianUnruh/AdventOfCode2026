import numpy as np
# takes string input of rectangular character grid with line breaks
# turns it into a matrix (list of lists) where:
# Outer list represents entire matrix
# Inner lists are matrix rows
# Indices of inner lists are matrix columns
def make_matrix(data: str):
    data_in_rows = data.split("\n")

    matrix = []
    for i in range(len(data_in_rows)):
        matrix_row = []
        rank = data_in_rows[i]
        for j in range(len(rank)):
            matrix_row.append(rank[j])
        matrix.append(matrix_row)

    return matrix

# takes matrix (List of lists) and returns list of tuples (tree coordinates)
def find_trees_in_matrix(matrix):

    trees = []
    for i in range(len(matrix)):
        row = matrix[i]
        for j in range(len(row)):
            if row[j] == "#":
                tree = (j, i)
                trees.append(tree)

    return trees

# takes matrix (NxN list of lists) and tree (tuple (x,y))
# looks for trees ("#" in matrix at:
# 1) same x but different y coordinates as tree
# 1) same y but different x coordinates as tree
# returns 2 sets of (x,y) tuples: vertical and horizontal trees
def find_trees_in_both_dirs(matrix, tree: tuple):
    x_coord = tree[0]
    y_coord = tree[1]

    vertical_trees = set()
    horizontal_trees = set()

    # Find vertical
    for i in range(len(matrix)):
        row = matrix[i]
        if row[x_coord] == "#":
            tree = (x_coord, i)
            vertical_trees.add(tree)
        else:
            continue

    # Find horizontal
    row = matrix[y_coord]
    for i in range(len(row)):
        if row[i] == "#":
            tree = (i, y_coord)
            horizontal_trees.add(tree)
        else:
            continue

    return vertical_trees, horizontal_trees

def is_tree(prop_tree: tuple, matrix):
    x = prop_tree[0]
    y = prop_tree[1]
    if x <= len(matrix[0]) and y <= len(matrix):
        if matrix[y][x] =="#":
            return True
        else:
            return False
    else:
        print("Tree outside the grid.")
        return False

def is_square(matrix, vert: tuple, hor: tuple, ref_tree: tuple):
    tree_to_check_x = hor[0]
    tree_to_check_y = vert[1]
    check_tree = (tree_to_check_x, tree_to_check_y)
    if is_tree(check_tree, matrix) and (ref_tree[0] == vert[0]) and (ref_tree[1] == hor[1]) and abs(vert[1] - ref_tree[1]) == abs(hor[0] - ref_tree[0]):
        return True
    else:
        return False

def return_squares_per_tree(matrix, tree: tuple):
    verts, hors = find_trees_in_both_dirs(matrix, tree)
    squares = []

    verts = set(verts) - {tree}
    hors = set(hors) - {tree}

    for vert in verts:
        for hor in hors:
            if is_square(matrix, vert, hor, tree):
                fourth = (hor[0], vert[1])
                square = {vert, hor, tree, fourth}
                if len(square) == 4:
                    squares.append(square)


    return squares if squares else None




#takes a square (set of 4 tuples (x,y) representing tree coordinates)
# Returns True if they are identical, False otherwise
# Works for empty sets too
def check_square_identical(tuple_set1: set, tuple_set2: set):
    if (not tuple_set1) or (not tuple_set2):
        if (not tuple_set1) and (not tuple_set2):
            return True
        else:
            return False

    nr_identical = 0
    for item in tuple_set1:
        if tuple_set2.__contains__(item):
            nr_identical += 1

    if nr_identical == 4:
        return True
    else:
        return False

def all_different(square, squarelist):
    all = len(squarelist)
    counter = 0
    all_diff = False
    for sq in squarelist:
        if not check_square_identical(square, sq):
            counter +=1
    if counter == all:
        all_diff = True

    return all_diff



def square_count(data):
    matrix = make_matrix(data)
    trees = find_trees_in_matrix(matrix)
    square_list = []
    for tree in trees:
        squares = return_squares_per_tree(matrix, tree)
        if squares is not None:
            for square in squares:
                if all_different(square, square_list):
                    square_list.append(square)

    count = len(square_list)
    return count

#--------------------------------------------
#PART 2
#--------------------------------------------

def predict_missing_rotated_coords(tree1: tuple, tree2: tuple):
    return

def is_rotated_square(tree1: tuple, tree2: tuple):
    if same_x_level(tree1, tree2):
        if same_y_level(tree1, tree2):
            return False # tree matched against itself
        else:
            # find trees up & down
            xdist = np.abs(tree1[0]-tree2[0])
            if xdist % 2 == 1:
                return False # 90° rotated squares have odd nrs of gaps between them
                # but that is the case if the difference itself is even
            else:

                offset = xdist / 2
                possible_coord1 = (tree1[])
    else:
        if same_y_level(tree1, tree2):
            # find trees left & right
        else:
            # more elaborate rotating rules necessary
    return

# do both trees have the same x coordinate?
def same_x_level(tree1: tuple, tree2: tuple):
    if tree1[0] == tree2[0]:
        return True
    else:
        return False

# do both trees have the same y coordinate?
def same_y_level(tree1: tuple, tree2: tuple):
    if tree1[1] == tree2[1]:
        return True
    else:
        return False



# checks whether the "higher" tree (lower y value) is "to the left" of the other
# (lower x value), because that determines in which direction to search the
# 2 remaining trees
def is_higher_left(tree1: tuple, tree2: tuple):
    # only takes tuples that are not on same x or y level
    x1 = tree1[0]
    y1 = tree1[1]

    x2 = tree2[0]
    y2 = tree2[1]

    # which one is higher? (smaller y)
    if y1 < y2:
        higher = tree1
        lower = tree2
    elif y1 > y2:
        higher = tree2
        lower = tree2
    else:
        print("is_higher_left: coords should not have same y level!")
        return

    # Is higher left? (smaller x)
    if higher[0] < lower[0]:
        return True
    elif higher[0] > lower[0]:
        return False
    else:
        print("is_higher_left: coords should not have same x level!")
        return


def rotate_back():
    return

def count_rotated():
    return