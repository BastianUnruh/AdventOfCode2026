import pytest
from helpers.helpers_day02 import (
    calculate_diff,
    single_distance,
    path_distance,
    colorRanks,
    find_color_with_largest_distance,
    rearrange
)

def test_calculate_diff():

    # forward distance
    assert calculate_diff(0, 3) == 3
    # same color
    assert calculate_diff(4, 4) == 6
    # backward distance
    assert calculate_diff(5, 3) == 4

    #Boundary Cases
    assert calculate_diff(5, 0) == 1
    assert calculate_diff(0, 5) == 5

def test_single_distance():
    # ["r", "o", "y", "g", "b", "v"]
    assert single_distance("r", "g") == 3
    assert single_distance("r", "r") == 6
    assert single_distance("b", "r") == 2
    assert single_distance("r", "v") == 5
    assert single_distance("v", "r") == 1

def test_path_distance():
    assert path_distance("rv") == 5
    assert path_distance("rvr") == 6
    assert path_distance("rvrgg") == 15
    assert path_distance("") == 0
    assert path_distance("r") == 0

def test_color_ranks():
    assert colorRanks("r") == {
        1: "o",
        2: "y",
        3: "g",
        4: "b",
        5: "v",
        6: "r"
    }

    assert colorRanks("v") == {
        1: "r",
        2: "o",
        3: "y",
        4: "g",
        5: "b",
        6: "v"
    }

def test_find_color_with_largest_distance():
    counts = {
        "r": 0,
        "o": 2,
        "y": 1,
        "g": 0,
        "b": 0,
        "v": 3
    }

    new_dict, new_color = find_color_with_largest_distance(
        counts, "r"
    )

    assert new_color == "v"

    assert new_dict == {
        "r": 0,
        "o": 2,
        "y": 1,
        "g": 0,
        "b": 0,
        "v": 2
    }

def test_rearrange():
    # ["r", "o", "y", "g", "b", "v"]
    assert rearrange("") == ""
    assert rearrange("r") == "r"
    assert rearrange("rr") == "rr"
    assert rearrange("rorgb") == "rrbgo"
