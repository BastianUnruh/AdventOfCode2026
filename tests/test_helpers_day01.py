import pytest
from helpers.helpers_day01 import multiply_three, make_sorted_count_dict_from_data, solve_multiplication, \
    day1_correct_file

data1 = ""
data2 = "56\n76\n56\n56\n76\n1"
data3 = "56\n76\n56\n56\n76\n76"
def test_make_sorted_count_dict_from_data():
    assert make_sorted_count_dict_from_data(data1) == {}
    assert make_sorted_count_dict_from_data(data2) == {
        1: 1,
        76: 2,
        56: 3
    }
    assert make_sorted_count_dict_from_data(data3) == {
        56: 3,
        76: 3
    }


countD = {
    5: 1,
    2: 2,
    7: 3,
    4: 4,
    10: 5,
    3: 6

}

countD2 = {
    0: 1,
    2: 2,
    7: 3,
    4: 4,
    10: 5,
    3: 6 }


def test_multiply_three():
    assert multiply_three(countD, "least") == 70
    assert multiply_three(countD, "most") == 120
    assert multiply_three(countD2, "least") == 0

test_data = "57\n57\n55\n57\n76\n78\n57\n45\n43\n78\n43\n76\n43\n78\n57\n45\n57\n76\n43\n43\n76"
def test_solve_multiplication():
    assert solve_multiplication(test_data, "most") == 186276
    assert solve_multiplication(test_data, "least") == 193050

def test_day1_correct_file():
    assert day1_correct_file(test_data) == True
    assert day1_correct_file("rogrrogbrrvog") == False
    assert day1_correct_file("rogrrog\nbrrvog") == False
    assert day1_correct_file("rogrrog\nbr??vog") == False
    assert day1_correct_file("") == False
    assert day1_correct_file("12345") == True
    assert day1_correct_file("[*4]") == False
    assert day1_correct_file("...\n###\n...") == False