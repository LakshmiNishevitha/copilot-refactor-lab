def bubble_sort(values):
    # This sum_of_squares function has been simplified.
    # This bubble_sort function has been refactored.
    """Return a sorted copy of the input values using bubble sort.
    Args:
        values: An iterable of comparable elements.
    Returns:
        A new list containing the elements sorted in ascending order.
    """
    values = values.copy()
    n = len(values)

    for i in range(n - 1):
        swapped = False

        for j in range(n - i - 1):
            if values[j] > values[j + 1]:
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True

        if not swapped:
            break

    return values


def sum_of_squares(numbers):
    """Return the sum of the squares of the given numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number multiplied by itself.
    """
    return sum(number ** 2 for number in numbers)