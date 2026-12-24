from typing import Literal

import anytree as at
from collections import deque

#------------------------------------
# Part 01
#------------------------------------

# takes the input dataset (1-line string, with the buttons space-separated)
# returns a list of string, with the items corresponding to the buttons
def import_buttons(data: str):
    buttons = data.split(" ")
    return buttons

# takes an input value (value of parent node whose children's values are calculated here)
# as well as a case (1 case for every button)
# and the button list (list of str)
# Calculates the resulting value of the button press according to the given rules
# returns the output value (positive or negative integer) or None
def do_math_with_button(input_val: int, case: int, buttons: list):
    if not (0 <= case < len(buttons)): # case does not match buttons
        return None

    button_used = buttons[case].strip("[")
    button_used = button_used.strip("]")

    button_used_characters = [x for x in button_used]

    # Backspace: Removes the rightmost digit. Leaves 0 as 0 and
    # turns 1-digit number into 0
    if button_used == "bksp":
        if -10 < input_val < 10: # this includes case when it is 0
            return 0

        input_val = str(input_val)
        output_val = int(input_val[:-1])

    # returns input value as its octal representation
    elif button_used == "oct":
        output_val = int(format(input_val, "o"))

    # e.g. [7->8]: Replaces digit by another digit
    # Warning, this only works if both numbers are indeed only 1 digit, which the puzzle rules imply.
    elif ("-" in button_used_characters) and (">" in button_used_characters):
        old_digit = str(button_used_characters[0])
        new_digit = str(button_used_characters[-1])

        input_val = str(input_val)
        output_val = input_val.replace(old_digit, new_digit)
        output_val = int(output_val)

    # multiplication
    elif "*" in button_used_characters:
        factor = int(button_used_characters[-1])
        output_val = input_val * factor

    # Floor division. If button asks for division by 0, returns None
    elif "/" in button_used_characters:
        if int(button_used_characters[-1]) == 0:
            return None
        elif input_val == 0:
            return 0
        else:
            output_val = input_val // int(button_used_characters[-1])

    # Append: Adds 1 digit to the right of existing digits or replaces 0 by that digit
    elif len(button_used_characters) == 1:
        if input_val == 0:
            output_val = int(button_used_characters[0])

        else:
            input_val = str(input_val)
            added_nr = str(button_used_characters[0])
            output_str = input_val+added_nr
            output_val = int(output_str)

    # There should be no datasets with other types of buttons. If there are, return None
    else:
        output_val = None

    return output_val

# creates children for a node (the "3gen" variation").
# If the current node is at depth 2 or lower, it creates 1 set of children that covers
# the cases for all button presses.
# It then recursively creates children for the children.
def create_children(node, buttons):
    if 0 <= node.depth < 3: # so layer 2 (grandchildren of root) is last layer
        # that can, itself, have children. In total there will be 3 layers below root
        node_val = node.name
        for i in range(len(buttons)):
            child_val = do_math_with_button(node_val, i, buttons)
            child = at.Node(child_val, node)
            if child_val is not None:
                create_children(child, buttons)
        return

    else:
        return

# creates a tree from the root.
# 2 versions: "3gen" creates a tree with height 3.
# "4dig" creates a tree, all of whose children have a digit count of 4 or lower.
def create_tree(buttons, mode:Literal["3gen", "4dig"]):
    root = at.Node(0)
    if mode == "3gen":
        create_children(root, buttons)
        return root
    elif mode == "4dig":
        create_children_4dig(root, buttons, set())
        return root

# calculates the sum of reachable numbers, based on the input dataset.
# "3gen" version: Sum of reachable numbers with at most 3 button presses
# "4dig" version: Sum of reachable numbers by any number of button presses,
# but maximum of 4 digits.
# This function is called on input dataset and outputs the final solution,
# so it encapsulates the entire puzzle.
def sum_of_reachable_numbers(data, mode:Literal["3gen", "4dig"]):
    buttons = import_buttons(data)
    if mode == "3gen":
        tree = create_tree(buttons, "3gen")
    elif mode == "4dig":
        tree = create_tree(buttons, "4dig")
    numberset = set()
    for i in range(4):
        desc = tree.descendants
        for j in range(len(desc)):
            tree_node = desc[j]
            nr =  tree_node.name
            numberset.add(nr)
    res = sum(numberset)
    return res

#------------------------------------
# Part 02
#------------------------------------

# 4digit version of create_children
# takes parent node, button list, and a visited set (node values already
# seen in previous steps of the recursion)
# generates children if the child val has less than 4 digits.
# Does not go over the same value twice (would potentially cause infinite recursion)
# Breadth first approach (works through tree level by level)
def create_children_4dig(node, buttons, visited: set):
    node_val = node.name
    visited.add(node_val)
    queue = deque([node])

    while queue:
        current_node = queue.popleft()
        for i in range(len(buttons)):
            child_val = do_math_with_button(current_node.name, i, buttons)

            if (child_val is not None) and (len(str(abs(child_val))) < 5) and (child_val not in visited):
                child = at.Node(child_val, current_node)
                visited.add(child_val)
                queue.append(child)

    return

# checks whether the input data file is appropriate for the puzzle:
# 1 line, containing characters "[]1234567890*/->octbksp",
# and each space-separated substring contains "[" and "]"
def day5_correct_file(data: str):
    data_list = data.split(" ")
    if (not data_list) or ("[/0]" in data_list):
        return False

    count_correct = 0
    for i in range(len(data_list)):
        s = data_list[i]
        if all(c in "[]1234567890*/->octbksp" for c in s) and ("[" in s) and ("]" in s):
            count_correct += 1
        else:
            continue

    return count_correct == len(data_list)







