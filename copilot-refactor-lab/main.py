def bubble_sort(items):
    """Return a sorted copy of an iterable using bubble sort.

    Args:
        items: An iterable of values that support comparison.

    Returns:
        A new list containing the values in ascending order.
    """
    items = list(items)
    n = len(items)

    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if items[j] > items[j + 1]:
                items[j], items[j + 1] = items[j + 1], items[j]
                swapped = True
        if not swapped:
            break

    return items


def sum_of_squares(numbers):
    """Return the sum of the squares of all values in an iterable.

    Args:
        numbers: An iterable of numeric values.

    Returns:
        The sum of each value multiplied by itself.
    """
    return sum(n * n for n in numbers)