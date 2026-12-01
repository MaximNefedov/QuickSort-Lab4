"""Быстрая сортировка целых чисел с тремя способами выбора опоры."""

import argparse
from random import randrange


PIVOT_MODES = ("right", "median3", "random")


def _choose_pivot_index(
    values: list[int], left: int, right: int, mode: str
) -> int:
    if mode == "right":
        return right
    if mode == "random":
        return randrange(left, right + 1)

    middle = (left + right) // 2
    candidates = (left, middle, right)
    return sorted(candidates, key=values.__getitem__)[1]


def _partition(values: list[int], left: int, right: int, mode: str) -> int:
    pivot_index = _choose_pivot_index(values, left, right, mode)
    values[pivot_index], values[right] = values[right], values[pivot_index]
    pivot = values[right]

    boundary = left
    for index in range(left, right):
        if values[index] < pivot:
            values[boundary], values[index] = values[index], values[boundary]
            boundary += 1

    values[boundary], values[right] = values[right], values[boundary]
    return boundary


def _sort_range(values: list[int], left: int, right: int, mode: str) -> None:
    while left < right:
        pivot_index = _partition(values, left, right, mode)

        # Рекурсия на меньшей части ограничивает глубину стека.
        if pivot_index - left < right - pivot_index:
            _sort_range(values, left, pivot_index - 1, mode)
            left = pivot_index + 1
        else:
            _sort_range(values, pivot_index + 1, right, mode)
            right = pivot_index - 1


def quick_sort(values: list[int], pivot: str = "right") -> list[int]:
    """Возвращает новый список целых чисел по возрастанию."""
    if pivot not in PIVOT_MODES:
        raise ValueError(f"Неизвестный режим выбора опоры: {pivot}")

    result = values.copy()
    _sort_range(result, 0, len(result) - 1, pivot)
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--pivot",
        choices=PIVOT_MODES,
        default="right",
        help="способ выбора опорного элемента (по умолчанию right)",
    )
    parser.add_argument("numbers", nargs="*", type=int, help="целые числа")
    args = parser.parse_args()
    print(quick_sort(args.numbers, pivot=args.pivot))


if __name__ == "__main__":
    main()
