from helpers.helpers_day05 import import_buttons, do_math_with_button, create_children, create_tree, \
    sum_of_reachable_numbers, create_children_4dig, day5_correct_file
import anytree as at


#------------------------------------
# Part 01
#------------------------------------

def test_import_buttons():
    assert import_buttons("[*1] [/5] [7->8]") == ["[*1]", "[/5]", "[7->8]"]
    assert import_buttons("[*1] [*1] [*1]") == ["[*1]", "[*1]", "[*1]"]
    assert import_buttons("") == [""]

button_lst = ["[1]", "[*3]", "[/5]", "[7->8]", "[oct]", "[bksp]"]
button_lst2 = ["[1]", "[*3]", "[/0]", "[7->8]", "[oct]", "[bksp]"]
def test_do_math_with_button():
    # positive values
    assert do_math_with_button(5, 0, button_lst) == 51 # 5 append 1
    assert do_math_with_button(5, 1, button_lst) == 15  # 5 * 3
    assert do_math_with_button(13, 2, button_lst) == 2  # 13 // 5
    assert do_math_with_button(7827, 3, button_lst) == 8828  # all 7 replaced by 8
    assert do_math_with_button(101, 4, button_lst) == 145  # 101 as octal
    assert do_math_with_button(25, 5, button_lst) == 2  # backspace on 25
    assert do_math_with_button(2, 5, button_lst) == 0  # backspace on 2
    # negative values
    assert do_math_with_button(-5, 0, button_lst) == -51
    assert do_math_with_button(-15, 1, button_lst) == -45
    assert do_math_with_button(-13, 2, button_lst) == -3
    assert do_math_with_button(-7827, 3, button_lst) == -8828
    assert do_math_with_button(-101, 4, button_lst) == -145
    assert do_math_with_button(-25, 5, button_lst) == -2
    assert do_math_with_button(-2, 5, button_lst) == 0
    # Zero
    assert do_math_with_button(0, 0, button_lst) == 1
    assert do_math_with_button(0, 1, button_lst) == 0
    assert do_math_with_button(0, 2, button_lst) == 0
    assert do_math_with_button(0, 2, button_lst2) is None
    assert do_math_with_button(5, 2, button_lst2) is None
    assert do_math_with_button(0, 3, button_lst) == 0
    assert do_math_with_button(0, 4, button_lst) == 0
    assert do_math_with_button(0, 5, button_lst) == 0


test_node = at.Node(3)
test_node2 = at.Node(0)
button_lst3 = ["[1]", "[*3]", "[/5]", "[7->8]", "[oct]", "[bksp]"]
def test_create_children():
    create_children(test_node, button_lst3)
    create_children(test_node2, button_lst3)
    assert len(test_node.children) == 6
    assert len(test_node2.children) == 6
    children = test_node.children
    children2 = test_node2.children
    child_vals = set([child.name for child in children])
    child_vals2 = set([child.name for child in children2])
    comparison_set = {31, 9, 0, 3, 3, 0}
    comparison_set2 = {1, 0, 0, 0, 0, 0}
    assert comparison_set == child_vals
    assert comparison_set2 == child_vals2


button_lst4 = ["[1]", "[*3]", "[/5]"]
def test_create_tree():
    # 3 generations of children
    tree = create_tree(button_lst3, "3gen")
    assert len(tree.children) == 6
    assert tree.height == 3
    count = sum(1 for node in tree.descendants if node.depth == 3)
    assert count == 216
    tree2 = create_tree(button_lst4, "3gen")
    assert len(tree2.children) == 3
    assert tree2.height == 3
    count2 = sum(1 for node in tree2.descendants if node.depth == 3)
    assert count2 == 27
    tree3 = create_tree(button_lst3, "4dig") # yes, tree three :D
    desc = tree3.descendants
    all_under_5dig = True
    for descendant in desc:
        if len(descendant.children) == 0:
            if len(str(descendant.name)) > 4:
                all_under_5dig = False
            else:
                continue
    assert all_under_5dig == True



button_lst5 = "[9] [*9] [/2] [1->9] [oct] [bksp]"
def test_sum_of_reachable_numbers():
    assert sum_of_reachable_numbers(button_lst5, "3gen") == 4268
    assert sum_of_reachable_numbers(button_lst5, "4dig") == 35332647

#------------------------------------
# Part 02
#------------------------------------

test_node3 = at.Node(8000)
test_node4 = at.Node(4000)
test_node5 = at.Node(2000)
test_node6 = at.Node(500)
test_node7 = at.Node(0)
button_lst6 = ["[*2]"]
def test_create_children_4dig():
    create_children_4dig(test_node3, button_lst6, set())
    create_children_4dig(test_node4, button_lst6, set())
    create_children_4dig(test_node5, button_lst6, set())
    create_children_4dig(test_node6, button_lst6, set())
    create_children_4dig(test_node7, button_lst6, set())
    assert len(test_node3.children) == 0
    assert len(test_node4.children) == 1
    assert test_node5.height == 2
    assert test_node6.height == 4
    assert test_node7.height == 0

button_lst7 = "[9] [*9] [/0] [1->9] [oct] [bksp]"
def test_day5_correct_file():
    assert day5_correct_file("rogrrogbrrvog") == False
    assert day5_correct_file("rogrrog\nbrrvog") == False
    assert day5_correct_file("rogrrog\nbr??vog") == False
    assert day5_correct_file("") == False
    assert day5_correct_file("12345") == False
    assert day5_correct_file("[*4]") == True
    assert day5_correct_file(button_lst5) == True
    assert day5_correct_file("...\n###\n...") == False
    assert day5_correct_file(button_lst7) == False







