from helpers.helpers_day03 import check_square_identical, make_matrix, find_trees_in_both_dirs, is_square, \
    find_trees_in_matrix, is_tree, return_squares_per_tree, all_different, square_count, same_x_level, same_y_level, \
    is_higher_left

#--------------------------------------------
#PART 1
#--------------------------------------------


str1 = "123\n456\n789"
str2 = ""
str3="###\n###\n###"
def test_make_matrix():
    assert make_matrix(str1) == [["1", "2", "3"], ["4", "5", "6"], ["7", "8", "9"]]
    assert make_matrix(str2) == [[]]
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

#Test Squares
# Template ".....\n.....\n.....\n.....\n....."
# Template ".......\n.......\n.......\n.......\n.......\n.......\n......."

tsq1 = "#...#\n.....\n.....\n.....\n#...#" # 1 Square; even under non-rotation
tsq2 = ".#...\n....#\n.....\n#....\n...#." # 1 Square only under rotation
tsq3 = "..#..\n.....\n#...#\n.....\n..#.." # 1 Square only under rotation
tsq4 = "....#..\n.......\n#......\n.......\n......#\n.......\n..#...." # 1 Square only under rotation
tsq5 = "#..#..#\n.......\n.......\n#..#..#\n.......\n.......\n#..#..#" # 6 Squares
tsq6 = "..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#.." # 6 Squares
tsq7 = "#.###\n.##.#\n##.##\n.#.#.\n.##.#" # 5 squares
tsq8 = "#######\n#######\n#######\n#######\n#######\n#######\n#######" # 196 squares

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

def test_is_higher_left():
    assert is_higher_left((0,1),(3,5)) == True
    assert is_higher_left((4, 1), (3, 5)) == False
    assert is_higher_left((0,4), (0,2)) is None
    assert is_higher_left((3, 4), (8, 4)) is None
    assert is_higher_left((0, 0), (0, 0)) is None