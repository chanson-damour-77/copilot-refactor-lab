import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([], []),
        ([1], [1]),
        ([3, 2, 1], [1, 2, 3]),
        ([1, 2, 3], [1, 2, 3]),
        ([3, 1, 3, 2, 1], [1, 1, 2, 3, 3]),
        ([0, -3, 5, -1], [-3, -1, 0, 5]),
    ],
)
def test_bubble_sort(numbers, expected):
    assert bubble_sort(numbers) == expected


def test_bubble_sort_returns_and_sorts_the_original_list():
    numbers = [4, 1, 3, 2]

    result = bubble_sort(numbers)

    assert result is numbers
    assert result == [1, 2, 3, 4]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([], 0),
        ([1, 2, 3], 14),
        ([0, -2, 5], 29),
        ([4], 16),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected


def test_sum_of_squares_accepts_a_generator():
    numbers = (number for number in range(5))

    assert sum_of_squares(numbers) == 30
