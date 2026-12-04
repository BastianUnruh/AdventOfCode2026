import pytest
from helpers.helpers_day01 import multiply_three

def test_multiply_three():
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
        3: 6

    }
    assert multiply_three(countD, "least") == 70
    assert multiply_three(countD, "most") == 120
    assert multiply_three(countD2, "least") == 0
