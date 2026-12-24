# takes string input of rectangular character grid with line breaks
# turns it into a matrix (list of lists) where:
# Outer list represents entire matrix
# Inner lists are matrix rows
# Indices of inner lists are matrix columns
def make_matrix(data: str):
    data_in_rows = data.splitlines()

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

# checks whether a tuple is a tree by checking whether the grid contains '#'
# at that position
# Returns Boolean
def is_tree(prop_tree: tuple, matrix):
    x = prop_tree[0]
    y = prop_tree[1]
    if (0 <= y < len(matrix)) and (0 <= x < len(matrix[0])):
        if matrix[y][x] =="#":
            return True
        else:
            return False
    else:
        return False

# checks whether 3 trees form a valid square by
# checking square sizes and checking whether the missing tree position is a tree
# Returns boolean
def is_square(matrix, vert: tuple, hor: tuple, ref_tree: tuple):
    tree_to_check_x = hor[0]
    tree_to_check_y = vert[1]
    check_tree = (tree_to_check_x, tree_to_check_y)
    if is_tree(check_tree, matrix) and (ref_tree[0] == vert[0]) and (ref_tree[1] == hor[1]) and abs(vert[1] - ref_tree[1]) == abs(hor[0] - ref_tree[0]):
        return True
    else:
        return False

# returns all (non-rotated) squares per tree.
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

# checks whether a square is different from all squares in a list of squares
# returns Boolean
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


# counts all non-rotated squares in the input data (encapsulates part 1 of puzzle)
# returns the number (int)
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

# if given 1 higher and 1 lower tree (same x level), predicts where the missing trees
# in a 90 degree rotated square would be
# Returns None if the gap between the trees is even.
def predict_missing_90deg_coords_hor(higher: tuple, lower: tuple):
    if higher is None or lower is None:
        return None, None

    if same_x_level(higher, lower) and (not same_y_level(higher, lower)):
        ydist = lower[1]-higher[1]
        if ydist % 2 == 0: # e.g. if higher is at y=1 and lower at y=5
            # which means, 2, 3, 4 are unoccupied, an uneven nr of gaps!
            offset = ydist / 2

            # mid-height, right tree
            mhr_x = lower[0] + offset # does not matter if x comes from lower or higher tree
            mhr_y = higher[1] + offset # higher y means lower tree
            mhr_tree = (int(mhr_x), int(mhr_y))

            # mid-height, left tree
            mhl_x = lower[0] - offset  # does not matter if x comes from lower or higher tree
            mhl_y = higher[1] + offset  # higher y means lower tree
            mhl_tree = (int(mhl_x), int(mhl_y))
            return mhl_tree, mhr_tree # left, right
        else:
            return None, None
    else:
        return None, None

# if given 1 left and 1 right tree (same y level), predicts where the missing trees
# in a 90 degree rotated square would be
# Returns None if the gap between the trees is even.
def predict_missing_90deg_coords_vert(left: tuple, right: tuple):
    if left is None or right is None:
        return None, None

    if same_y_level(left, right) and (not same_x_level(left, right)):
        xdist = right[0] - left[0]
        if xdist % 2 == 0:
            offset = xdist / 2

            # middle-position, higher tree
            mph_x = left[0] + offset
            mph_y = left[1] - offset # higher means lower y
            mph_tree = (int(mph_x), int(mph_y))

            # middle-position, lower tree
            mpl_x = left[0] + offset
            mpl_y = left[1] + offset
            mpl_tree = (int(mpl_x), int(mpl_y))
            return mph_tree, mpl_tree # higher, lower
        else:
            return None, None
    else:
        return None, None

# returns 90° rotated square if:
# 1) the 2 given trees are on same x or same y level (but not both) and
# 2) have an odd nr of spaces between them on that level
# 3) the coordinates at the predicted spots for the 2 missing trees are trees
# Else returns None
def get_ninety_degree_square(matrix, tree1: tuple, tree2: tuple):
    if tree1 is None or tree2 is None:
        return None

    # potential 90° square if: both trees on same x OR (exclusive) on same y level
    if same_x_level(tree1, tree2) and (not same_y_level(tree1, tree2)):
        # predict where the missing coordinates of 90° rotated square are
        # (same x level)
        higher, lower = higher_lower(tree1, tree2)
        tree3, tree4 = predict_missing_90deg_coords_hor(higher, lower)
        if tree3 is not None and tree4 is not None: # None is returned in cases of even nr of gaps between trees
            # check if there are actually trees at these coordinates
            if is_tree(tree1, matrix) and is_tree(tree2, matrix) and is_tree(tree3, matrix) and is_tree(tree4, matrix):
                square = {tree1, tree2, tree3, tree4}
                return square
            else:
                return None
        else:
            return None
    elif same_x_level(tree1, tree2) and same_y_level(tree1, tree2):
        # tried tree against itself: can't find square
        return None
    elif (not same_x_level(tree1, tree2)) and same_y_level(tree1, tree2):
        # predict where the missing coordinates of 90° rotated square are
        # (same y level)
        left, right = left_right(tree1, tree2)
        tree3, tree4 = predict_missing_90deg_coords_vert(left, right)
        if tree3 is not None and tree4 is not None: # None is returned in cases of even nr of gaps between trees
            if is_tree(tree1, matrix) and is_tree(tree2, matrix) and is_tree(tree3, matrix) and is_tree(tree4, matrix):
                square = {tree1, tree2, tree3, tree4}
                return square
            else:
                return None
        else:
            return None
    else:
        return None

# if given a "higher, left" and a "lower, right" tree
# ("higher" = smaller y, "right" = larger x)
# returns a list of 2 lists with 2 tuples each
# (both missing tree coordinates for both possible squares)
def predict_missing_coords_higher_left(higher_left: tuple, lower_right: tuple):

    #check:
    # non-identical trees, different x and y,
    # higher_left is actually higher & left
    if(higher_left[1] < lower_right[1]) and (higher_left[0] < lower_right[0]):
        offset_height = lower_right[1]-higher_left[1]
        offset_width = lower_right[0]-higher_left[0]

        total_off = offset_height + offset_width
        # 2 possible sets of coordinates that form square with these 2
        # "top":
        thl_x = higher_left[0] + offset_height # "top_higher_left"
        thl_y = higher_left[1] - offset_width

        tlr_x = thl_x + offset_width
        tlr_y = thl_y + offset_height
        coords_top = [(thl_x, thl_y), (tlr_x, tlr_y)]

        # "bottom":
        bhl_x = higher_left[0] - offset_height
        bhl_y = higher_left[1] + offset_width

        blr_x = bhl_x + offset_width
        blr_y = bhl_y + offset_height
        coords_bottom = [(bhl_x, bhl_y), (blr_x, blr_y)]

        return [coords_top, coords_bottom]
    else:
        return None

# if given a "higher, right" and a "lower, left" tree
# ("higher" = smaller y, "right" = larger x)
# returns a list of 2 lists with 2 tuples each
# (both missing tree coordinates for both possible squares)
def predict_missing_coords_higher_right(higher_right: tuple, lower_left: tuple):

    # check:
    # non-identical trees, different x and y,
    # higher_right is actually higher & right
    if (higher_right[1] < lower_left[1]) and (higher_right[0] > lower_left[0]):
        offset_height = lower_left[1] - higher_right[1] # positive
        offset_width = higher_right[0] - lower_left[0] # positive

        total_off = offset_height + offset_width
        # 2 possible sets of coordinates that form square with these 2
        # "left":
        lhr_x = higher_right[0] - offset_height
        lhr_y = higher_right[1] - offset_width

        lll_x = lhr_x - offset_width
        lll_y = lhr_y + offset_height
        coords_left = [(lhr_x, lhr_y), (lll_x, lll_y)]

        #"right":
        rhr_x = higher_right[0] + offset_height
        rhr_y = higher_right[1] + offset_width

        rll_x = rhr_x - offset_width
        rll_y = rhr_y + offset_height
        coords_right = [(rhr_x, rhr_y), (rll_x, rll_y)]
        return [coords_left, coords_right]
    else:
        return None

# takes matrix (with tree grid) and 2 tuples with tree coordinates.
# returns list of 0-2 rotated squares that correspond to the 2 input trees.
# A square is a set of 4 tuples (x,y).
# returns empty list if both trees are the same tree,
# or if they are both on the same x or y level (since a separate method finds 90° rotated squares)
# or if neither of the 2 possible squares have trees at all 4 positions.
def get_rotated_squares(matrix, tree1: tuple, tree2: tuple):
    if tree1 is None or tree2 is None:
        return []
    elif same_x_level(tree1, tree2) or same_y_level(tree1, tree2):
        return []
    else:
        hileft = is_higher_left(tree1, tree2)
        if hileft:
            # look for coords with higher_left version of method
            higher_left, lower_right = get_higher_left(tree1, tree2)


            coord_list = predict_missing_coords_higher_left(higher_left, lower_right)
            if coord_list is not None:
                squares = []
                sq1_tree3 = coord_list[0][0]
                sq1_tree4 = coord_list[0][1]

                sq2_tree3 = coord_list[1][0]
                sq2_tree4 = coord_list[1][1]
                if is_tree(tree1, matrix) and is_tree(tree2, matrix) and is_tree(sq1_tree3, matrix) and is_tree(sq1_tree4, matrix):
                    square1 = {tree1, tree2, sq1_tree3, sq1_tree4}
                    squares.append(square1)

                # checks coords for both potential squares independently,
                # this is why this is not an elif
                if is_tree(tree1, matrix) and is_tree(tree2, matrix) and is_tree(sq2_tree3, matrix) and is_tree(sq2_tree4, matrix):
                    square2 = {tree1, tree2, sq2_tree3, sq2_tree4}
                    squares.append(square2)
                return squares
            else:
                return []

        else: # if higher is right: use higher_right version
            higher_right, lower_left = get_higher_right(tree1, tree2)

            coord_list = predict_missing_coords_higher_right(higher_right, lower_left)
            if coord_list is not None:
                squares = []
                sq1_tree3 = coord_list[0][0]
                sq1_tree4 = coord_list[0][1]

                sq2_tree3 = coord_list[1][0]
                sq2_tree4 = coord_list[1][1]
                if is_tree(tree1, matrix) and is_tree(tree2, matrix) and is_tree(sq1_tree3, matrix) and is_tree(
                        sq1_tree4, matrix):
                    square1 = {tree1, tree2, sq1_tree3, sq1_tree4}
                    squares.append(square1)

                # checks coords for both potential squares independently,
                # this is why this is not an elif
                if is_tree(tree1, matrix) and is_tree(tree2, matrix) and is_tree(sq2_tree3, matrix) and is_tree(
                        sq2_tree4, matrix):
                    square2 = {tree1, tree2, sq2_tree3, sq2_tree4}
                    squares.append(square2)
                return squares
            else:
                return []



# do both trees have the same x coordinate?
# returns boolean True or False
def same_x_level(tree1: tuple, tree2: tuple):
    if tree1[0] == tree2[0]:
        return True
    else:
        return False

# do both trees have the same y coordinate?
# returns boolean True or False
def same_y_level(tree1: tuple, tree2: tuple):
    if tree1[1] == tree2[1]:
        return True
    else:
        return False

# takes 2 trees and returns them in order of (higher, lower),
# with "higher" meaning lower y value (y increases towards bottom of the grid).
# Returns (None, None) if they are both on the same y value
def higher_lower(tree1: tuple, tree2: tuple):
    y1 = tree1[1]
    y2 = tree2[1]

    if y1 < y2:
        higher = tree1
        lower = tree2
        return higher, lower
    elif y1 > y2:
        higher = tree2
        lower = tree1
        return higher, lower
    else:
        return None, None

# checks which of the trees is left (lower x) and which is right (higher x).
# Returns them in order (left, right)
# Returns (None, None) if they are both on the same x value
def left_right(tree1: tuple, tree2: tuple):
    x1 = tree1[0]
    x2 = tree2[0]

    if x1 < x2:
        left = tree1
        right = tree2
        return left, right
    elif x1 > x2:
        left = tree2
        right = tree1
        return left, right
    else:
        return None, None

# checks whether the "higher" tree (lower y value) is "to the left" of the other
# (lower x value), because that determines in which direction to search the
# trees for the potential squares
def is_higher_left(tree1: tuple, tree2: tuple):
    higher, lower = higher_lower(tree1, tree2)
    if (higher is None) and (lower is None):
        return None
    else:
        left, right = left_right(higher, lower)
        if (left is None) and (right is None):
            return None
        else:
            if left == higher:
                return True
            else:
                return False

# returns (higher_left) and (lower_right) tuples only if the higher one is left
# Else it returns None
def get_higher_left(tree1: tuple, tree2: tuple):
    higher, lower = higher_lower(tree1, tree2)
    if (higher is None) and (lower is None):
        return None
    else:
        left, right = left_right(higher, lower)
        if (left is None) and (right is None):
            return None
        else:
            if left == higher:
                return left, right
            else:
                return None

# returns (higher_right) and (lower_left) tuples only if the higher one is right
# Else it returns None
def get_higher_right(tree1: tuple, tree2: tuple):
    higher, lower = higher_lower(tree1, tree2)
    if (higher is None) and (lower is None):
        return None
    else:
        left, right = left_right(higher, lower)
        if (left is None) and (right is None):
            return None
        else:
            if right == higher:
                return right, left
            else:
                return None

# counts all squares on the grid, including rotated ones (90° and other).
def count_all_squares(data):
    normal_squares = square_count(data)
    matrix = make_matrix(data)
    trees = find_trees_in_matrix(matrix)
    square_list = []
    for tree1 in trees:
        for tree2 in trees:
            if tree1 != tree2:

                # 90 degree rotated squares
                if same_x_level(tree1, tree2) or same_y_level(tree1, tree2):
                    pot_ninety = get_ninety_degree_square(matrix, tree1, tree2)
                    if pot_ninety is not None and all_different(pot_ninety, square_list):
                        square_list.append(pot_ninety)
                    else:
                        continue
                # rotated in some other way
                else:
                    pot_rot = get_rotated_squares(matrix, tree1, tree2)
                    if pot_rot: # list contains squares
                        for i in range(len(pot_rot)):
                            if pot_rot[i] is not None and all_different(pot_rot[i], square_list):
                                square_list.append(pot_rot[i])
            else:
                continue
    count_rot = len(square_list)
    sum_squares = normal_squares + count_rot
    return sum_squares

# checks whether the input data file is appropriate for the puzzle:
# Grid with all rows being the same length, and containing only '.' and '#'.
def day3_correct_file(data: str):
    data_list = data.splitlines()
    if not data_list:
        return False

    count_correct = 0
    for i in range(len(data_list)):
        if (all(c in ".#" for c in data_list[i])) and (len(data_list[i]) == len(data_list[0])):
            count_correct += 1
        else:
            continue

    return count_correct == len(data_list)
