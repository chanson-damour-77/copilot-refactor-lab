"""Utility functions for sorting integers and summing squared numbers."""


# This function has been refactored.
def bubble_sort(numbers: list[int]) -> list[int]:
    """Sort a list of integers in ascending order using bubble sort.

    Args:
        numbers: The list of integers to sort in place.

    Returns:
        The sorted list.
    """
    for end in range(len(numbers) - 1, 0, -1):
        if not any(numbers[index] > numbers[index + 1] for index in range(end)):
            break

        for index in range(end):
            if numbers[index] > numbers[index + 1]:
                numbers[index], numbers[index + 1] = numbers[index + 1], numbers[index]

    return numbers


# This function has been simplified.
def sum_of_squares(numbers):
    """Return the sum of the squares of all numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number multiplied by itself.
    """
    return sum(n ** 2 for n in numbers)


if __name__ == "__main__":
    print(bubble_sort([64, 34, 25, 12, 22, 11, 90]))
