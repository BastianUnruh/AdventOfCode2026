from helpers.helpers_day03 import check_square_identical, make_matrix, find_trees_in_both_dirs, is_square, \
    find_trees_in_matrix, is_tree, return_squares_per_tree, all_different, square_count, same_x_level, same_y_level, \
    is_higher_left, higher_lower, left_right, get_higher_left, get_higher_right, predict_missing_90deg_coords_hor, \
    predict_missing_90deg_coords_vert, get_ninety_degree_square, predict_missing_coords_higher_left, \
    predict_missing_coords_higher_right, get_rotated_squares, count_all_squares, day3_correct_file

#--------------------------------------------
#PART 1
#--------------------------------------------


str1 = "123\n456\n789"
str2 = ""
str3="###\n###\n###"
def test_make_matrix():
    assert make_matrix(str1) == [["1", "2", "3"], ["4", "5", "6"], ["7", "8", "9"]]
    assert make_matrix(str2) == []
    assert make_matrix(str3) == [["#", "#", "#"], ["#", "#", "#"], ["#", "#", "#"]]

matrTreeFind = [["#", ".", ".",".","."],
              [".", ".", ".",".","."],
              [".", ".", ".",".","."],
              [".", ".", ".","#","#"],
              [".", ".", ".",".","."],]
noTreeFind = [[".", ".", ".",".","."],
              [".", ".", ".",".","."],
              [".", ".", ".",".","."],
              [".", ".", ".",".","."],
              [".", ".", ".",".","."],]
def test_find_trees_in_matrix():
    assert find_trees_in_matrix(matrTreeFind) == [(0,0), (3,3), (4,3)]
    assert find_trees_in_matrix(noTreeFind) == []

matrTrees1 = [["#", ".", ".",".","."],
              [".", ".", ".",".","."],
              [".", ".", ".",".","."],
              [".", ".", ".","#","#"],
              [".", ".", ".",".","."],]
tree1 = (0,3)
tree2 = (0,4)
tree3 = (1,1)
def test_find_trees_in_both_dirs():
    assert find_trees_in_both_dirs(matrTrees1, tree1) == ({(0,0)}, {(3,3), (4,3)})
    assert find_trees_in_both_dirs(matrTrees1, tree2) == ({(0, 0)}, set())
    assert find_trees_in_both_dirs(matrTrees1, tree3) == (set(), set())

propT1 = (3,3)
propT2 = (4,4)
def test_is_tree():
    assert is_tree(propT1, matrTrees1) == True
    assert is_tree(propT2, matrTrees1) == False



hor = (4, 3)
hor_sq = (3, 3)
hor_rect = (3, 4)
vert = (0, 0)
ref = (0, 3)
ref2 = (0,4)
# 3x3 square: (0,0), (3,0), (0,3), (3,3)
matrSquareTest1 = [["#", ".", ".","#","."],
                 [".", ".", ".",".","."],
                 [".", ".", ".",".","."],
                 ["#", ".", ".","#","."],
                 [".", ".", ".",".","."],]

# 3 wide x 4 tall rectangle: (0,0), (3,0), (0,4), (3,4) -> not a square
matrSquareTest3 = [["#", ".", ".","#","."],
                 [".", ".", ".",".","."],
                 [".", ".", ".",".","."],
                 [".", ".", ".",".","."],
                 ["#", ".", ".","#","."],]

matrSquareTest2 = [["#", ".", ".",".","."],
                 [".", ".", ".",".","."],
                 [".", ".", ".",".","."],
                 ["#", ".", ".",".","#"],
                 [".", ".", ".",".","."],]
def test_is_square():
    assert is_square(matrSquareTest1, vert, hor_sq, ref) == True
    assert is_square(matrSquareTest2, vert, hor, ref) == False   # fourth corner (4,0) missing
    assert is_square(matrSquareTest3, vert, hor_rect, ref2) == False  # all 4 corners present, but rectangle

matrSquareTest4 = [["#", ".", ".",".","#"],
                 [".", ".", ".",".","."],
                 ["#", ".", "#",".","."],
                 [".", ".", ".",".","."],
                 ["#", ".", "#",".","#"],]
def test_return_squares_per_tree():
    assert return_squares_per_tree(matrSquareTest1, ref) == [{(0,0), (0,3), (3,0), (3,3)}]
    assert return_squares_per_tree(matrSquareTest2, ref) is None
    assert return_squares_per_tree(matrSquareTest1, (1,1)) is None
    assert return_squares_per_tree(matrSquareTest3, ref2) is None  # rectangle only
    # order of returned squares depends on set iteration, so compare order-independently
    squares4 = return_squares_per_tree(matrSquareTest4, ref2)
    assert len(squares4) == 2
    assert {frozenset(s) for s in squares4} == {frozenset({(0,2), (0,4), (2,4), (2,2)}),
                                                frozenset({(0,0), (0,4), (4,0), (4,4)})}


set1 = {(1, 2), (3, 4), (5, 6), (7, 8)}
set2 = {(1, 2), (3, 4), (5, 6), (7, 8)}
set3 = {(1, 2), (3, 4), (5, 6), (7, 9)}
set4 = {}
set5 = {}
def test_check_square_identical():
    assert check_square_identical(set1, set2) == True
    assert check_square_identical(set4, set5) == True
    assert check_square_identical(set1, set4) == False
    assert check_square_identical(set1, set3) == False

testsq = {(1, 2), (3, 4), (5, 6), (7, 8)}
set_d1 = [{(1, 2), (3, 4), (5, 6), (7, 8)}, {(1, 2), (3, 4), (5, 6), (7, 9)}]
set_d2 = [{(1, 2), (3, 4), (5, 6), (7, 7)}, {(1, 2), (3, 4), (5, 6), (7, 9)}]
set_d3 = []
def test_all_different():
    assert all_different(testsq, set_d1) == False
    assert all_different(testsq, set_d2) == True
    assert all_different(testsq, set_d3) == True




data1="#.....#\n.......\n#..#...\n.......\n.......\n#..#..#\n......."
data2=""
data3="###\n###\n###"
data4="...\n...\n..."
def test_square_count():
    assert square_count(data1) == 1  # only the 3x3 square at (0,2); the rest are rectangles
    assert square_count(data2) == 0
    assert square_count(data3) == 5
    assert square_count(data4) == 0


# Examples from the puzzle description (map -> expected number of squares)
puzzle_examples = [
    ("#...#\n.....\n.....\n.....\n#...#", 1),
    (".#..#\n.....\n.....\n.#..#\n.....", 1),
    (".....\n.....\n.##..\n.##..\n.....", 1),
    ("#.###\n.##.#\n##.##\n.#.#.\n.##.#", 1),
    ("#..#\n.##.\n.##.\n#..#", 2),
    ("#...#\n.....\n..#.#\n.....\n#.#.#", 2),
    ("#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#", 2),
    (".##..\n.##.#\n.....\n#.##.\n..##.", 2),
    ("#.#.#\n.....\n#.#.#\n.....\n#.#.#", 5),
    ("#####\n#####\n#####\n#####\n#####", 30),
]
def test_square_count_puzzle_examples():
    for grid, expected in puzzle_examples:
        assert square_count(grid) == expected, grid


#--------------------------------------------
#PART 2
#--------------------------------------------

def test_predict_missing_90deg_coords_hor():
    assert predict_missing_90deg_coords_hor((2,0),(2,4)) == ((0,2), (4,2))
    assert predict_missing_90deg_coords_hor((2, 0), (3, 4)) == (None, None)
    assert predict_missing_90deg_coords_hor((2, 0), (2, 5)) == (None, None)
    assert predict_missing_90deg_coords_hor((0,2), (4,2)) == (None, None)
    assert predict_missing_90deg_coords_hor((0, 0), (0,0)) == (None, None)
    assert predict_missing_90deg_coords_hor((3, 5), (3, 5)) == (None, None)
    assert predict_missing_90deg_coords_hor(None, (3, 5)) == (None, None)
    assert predict_missing_90deg_coords_hor((3, 5), None) == (None, None)
    assert predict_missing_90deg_coords_hor(None, None) == (None, None)


def test_predict_missing_90deg_coords_vert():
    assert predict_missing_90deg_coords_vert((2,0),(2,4)) == (None, None)
    assert predict_missing_90deg_coords_vert((2, 5), (6, 4)) == (None, None)
    assert predict_missing_90deg_coords_vert((0, 2), (5, 2)) == (None, None)
    assert predict_missing_90deg_coords_vert((0,2), (4,2)) == ((2,0),(2,4))
    assert predict_missing_90deg_coords_vert((0, 0), (0,0)) == (None, None)
    assert predict_missing_90deg_coords_vert((3, 5), (3, 5)) == (None, None)
    assert predict_missing_90deg_coords_hor(None, (3, 5)) == (None, None)
    assert predict_missing_90deg_coords_hor((3, 5), None) == (None, None)
    assert predict_missing_90deg_coords_hor(None, None) == (None, None)

matrix_90_1 = [[".",".","#",".","."], [".",".",".",".","."], ["#",".",".",".","#"], [".",".",".",".","."],[".",".","#",".","."]]
matrix_90_2 = [[".",".",".",".","."], [".",".",".",".","."], ["#",".",".",".","#"], [".",".",".",".","."],[".",".","#",".","."]]
matrix_90_3 = [[".",".","#",".","."], [".",".",".",".","."], [".",".",".",".","#"], [".",".",".",".","."],[".",".","#",".","."]]
def test_get_ninety_degree_square():
    assert get_ninety_degree_square(matrix_90_1, (0,2), (4,2)) == {(0,2), (4,2), (2,0),(2,4)}
    assert get_ninety_degree_square(matrix_90_1, (2,0),(2,4)) == {(0,2), (4,2), (2,0),(2,4)}
    assert get_ninety_degree_square(matrix_90_1, (0, 2), (0, 2)) is None
    assert get_ninety_degree_square(matrix_90_1, (0, 0), (0, 0)) is None
    assert get_ninety_degree_square(matrix_90_2, (0, 2), (4, 2)) is None
    assert get_ninety_degree_square(matrix_90_3, (2, 0), (2, 4)) is None
    assert get_ninety_degree_square(matrix_90_1, (0, 2), (2,0)) is None # found by other function

def test_predict_missing_coords_higher_left():
    assert predict_missing_coords_higher_left((4,5),(7,6)) == [[(5,2),(8,3)],[(3,8), (6,9)]]
    assert predict_missing_coords_higher_left((4, 2), (5, 5)) == [[(7,1), (8, 4)], [(1,3), (2,6)]]
    assert predict_missing_coords_higher_left((4, 4), (6,6)) == [[(6,2), (8, 4)], [(2,6), (4,8)]]
    assert predict_missing_coords_higher_left((5,4), (5,4)) is None
    assert predict_missing_coords_higher_left((0, 0), (0, 0)) is None
    assert predict_missing_coords_higher_left((9, 5), (7, 6)) is None
    assert predict_missing_coords_higher_left((4, 6), (9, 6)) is None
    assert predict_missing_coords_higher_left((4, 5), (4, 6)) is None


def test_predict_missing_coords_higher_right():
    assert predict_missing_coords_higher_right((6,3),(5,6)) == [[(3,2),(2,5)],[(9,4), (8,7)]]
    assert predict_missing_coords_higher_right((7,4), (5,6)) == [[(5,2), (3, 4)], [(9,6), (7,8)]]
    assert predict_missing_coords_higher_right((8,4), (5,5)) == [[(7,1), (4,2)], [(9,7), (6,8)]]
    assert predict_missing_coords_higher_right((5,4), (5,4)) is None
    assert predict_missing_coords_higher_right((0, 0), (0, 0)) is None
    assert predict_missing_coords_higher_right((4, 5), (7, 6)) is None
    assert predict_missing_coords_higher_right((4, 6), (9, 6)) is None
    assert predict_missing_coords_higher_right((4, 5), (4, 6)) is None

test_rot_mat = [[".", ".", ".", ".", ".", ".", ".", ".", ".","."],
                [".", ".", ".", ".", ".", ".", ".", ".", ".","."],
                [".", ".", ".", "#", ".", ".", ".", ".", ".","."],
                [".", ".", ".", ".", ".", ".", "#", ".", ".","."],
                [".", ".", ".", ".", ".", ".", ".", ".", ".","#"],
                [".", ".", "#", ".", ".", ".", ".", ".", ".","."],
                [".", ".", ".", ".", ".", "#", ".", ".", ".","."],
                [".", ".", ".", ".", ".", ".", ".", ".", "#","."],
                [".", ".", ".", ".", ".", ".", ".", ".", ".","."],
                [".", ".", ".", ".", ".", ".", ".", ".", ".","."]]
test_rot_mat2 = [["#", ".", "#", ".", ".", ".", ".", ".", ".","."],
                [".", ".", ".", ".", ".", ".", ".", ".", ".","."],
                ["#", ".", "#", ".", ".", ".", ".", ".", ".","."],
                [".", ".", ".", ".", ".", ".", "#", ".", ".","."],
                [".", ".", ".", ".", ".", ".", ".", ".", ".","#"],
                [".", ".", "#", ".", ".", ".", ".", ".", ".","."],
                [".", ".", ".", ".", ".", "#", ".", ".", ".","."],
                [".", ".", ".", ".", ".", ".", ".", ".", "#","."],
                [".", ".", ".", ".", ".", ".", ".", ".", ".","."],
                [".", ".", ".", ".", ".", ".", ".", ".", ".","."]]
def test_get_rotated_squares():
    assert get_rotated_squares(test_rot_mat, (6,3),(5,6)) == [{(6,3), (5,6), (3,2),(2,5)},{(6,3), (5,6), (9,4), (8,7)}]
    assert get_rotated_squares(test_rot_mat2, (6, 3), (5, 6)) == [{(6, 3), (5, 6), (9, 4), (8, 7)}]
    assert get_rotated_squares(test_rot_mat, (8, 7), (5, 6)) == [{(6, 3), (5, 6), (9, 4), (8, 7)}]
    assert get_rotated_squares(test_rot_mat, (8, 7), (8,7)) == []
    assert get_rotated_squares(test_rot_mat, None, (8, 7)) == []
    assert get_rotated_squares(test_rot_mat2, (0,0), (0,2)) == []

def test_same_x_level():
    assert same_x_level((1,2), (1,3)) == True
    assert same_x_level((2, 2), (1, 3)) == False
    assert same_x_level((2, 5), (1, 5)) == False
    assert same_x_level((0, 0), (0, 0)) == True

def test_same_y_level():
    assert same_y_level((1,2), (4,2)) == True
    assert same_y_level((2, 2), (2, 3)) == False
    assert same_y_level((2, 5), (1, 3)) == False
    assert same_y_level((0, 0), (0, 0)) == True

def test_higher_lower():
    assert higher_lower((3,7), (3,3)) == ((3,3), (3,7))
    assert higher_lower((6, 7), (3, 3)) == ((3, 3), (6, 7))
    assert higher_lower((6, 7), (3, 9)) == ((6, 7), (3,9))
    assert higher_lower((3, 7), (3, 7)) == (None, None)
    assert higher_lower((0, 0), (0, 0)) == (None, None)

def test_left_right():
    assert left_right((3,7), (3,3)) == (None, None)
    assert left_right((6, 7), (3, 9)) == ((3, 9), (6, 7))
    assert left_right((6, 7), (3, 3)) == ((3, 3), (6, 7))
    assert left_right((3, 7), (3, 7)) == (None, None)
    assert left_right((0, 0), (0, 0)) == (None, None)

def test_is_higher_left():
    assert is_higher_left((0,1),(3,5)) == True
    assert is_higher_left((4, 1), (3, 5)) == False
    assert is_higher_left((0,4), (0,2)) is None
    assert is_higher_left((3, 4), (8, 4)) is None
    assert is_higher_left((0, 0), (0, 0)) is None

def test_get_higher_left():
    assert get_higher_left((0, 1), (3, 5)) == ((0,1), (3,5))
    assert get_higher_left((4, 1), (3, 5)) is None
    assert get_higher_left((0, 4), (0, 2)) is None
    assert get_higher_left((3, 4), (8, 4)) is None
    assert get_higher_left((0, 0), (0, 0)) is None

def test_get_higher_right():
    assert get_higher_right((0, 1), (3, 5)) is None
    assert get_higher_right((4, 1), (3, 5)) == ((4,1), (3,5))
    assert get_higher_right((0, 4), (0, 2)) is None
    assert get_higher_right((3, 4), (8, 4)) is None
    assert get_higher_right((0, 0), (0, 0)) is None


#Test Squares

tsq1 = "#...#\n.....\n.....\n.....\n#...#" # 1 Square
tsq2 = ".#...\n....#\n.....\n#....\n...#." # 1 Square
tsq3 = "..#..\n.....\n#...#\n.....\n..#.." # 1 Square
tsq4 = "....#..\n.......\n#......\n.......\n......#\n.......\n..#...." # 1 Square
tsq5 = "#..#..#\n.......\n.......\n#..#..#\n.......\n.......\n#..#..#" # 6 Squares
tsq6 = "..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#.." # 6 Squares
tsq7 = "#.###\n.##.#\n##.##\n.#.#.\n.##.#" # 5 squares
tsq8 = "#######\n#######\n#######\n#######\n#######\n#######\n#######" # 196 squares
def test_count_all_squares():
    assert count_all_squares(tsq1) == 1
    assert count_all_squares(tsq2) == 1
    assert count_all_squares(tsq3) == 1
    assert count_all_squares(tsq4) == 1
    assert count_all_squares(tsq5) == 6
    assert count_all_squares(tsq6) == 6
    assert count_all_squares(tsq7) == 5
    assert count_all_squares(tsq8) == 196

def test_day3_correct_file():
    assert day3_correct_file("rogrrogbrrvog") == False
    assert day3_correct_file("rogrrog\nbrrvog") == False
    assert day3_correct_file("rogrrog\nbr??vog") == False
    assert day3_correct_file("") == False
    assert day3_correct_file("12345") == False
    assert day3_correct_file("[*4]") == False
    assert day3_correct_file("...\n###\n...") == True
    assert day3_correct_file("...\n#a#\n...") == False
    assert day3_correct_file("...\n#..#\n...") == False