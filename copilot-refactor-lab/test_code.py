import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    "items, expected",
    [
        ([3, 1, 2], [1, 2, 3]),
        ([5, 5, 1], [1, 5, 5]),
        ([], []),
        ([1], [1]),
        ((3, 2, 1), [1, 2, 3]),
    ],
)
def test_bubble_sort(items, expected):
    assert bubble_sort(items) == expected


def test_bubble_sort_does_not_modify_original_list():
    items = [3, 1, 2]

    bubble_sort(items)

    assert items == [3, 1, 2]


@pytest.mark.parametrize(
    "numbers, expected",
    [
        ([1, 2, 3], 14),
        ([0, -2, 4], 20),
        ([], 0),
        ((2, 2), 8),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected