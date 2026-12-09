#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Исправленная версия быстрой сортировки (КИМ-01).

Исправлены:
1. Потеря дубликатов -> трёхпутевое разбиение (smaller / equal / larger).
2. Деградация до O(n^2) и RecursionError на упорядоченных входах -> случайный pivot.
3. Неверная оценка памяти в docstring -> указано фактическое O(n).
"""
from __future__ import annotations
import random


def quicksort(data: list[int]) -> list[int]:
    """Sort a list of integers using randomized 3-way quicksort.

    Expected time complexity: O(n log n) on all input classes.
    Space complexity: O(n) for auxiliary lists created during recursion.
    The input list is not modified; a new sorted list is returned.
    """
    if len(data) <= 1:
        return list(data)
    pivot = random.choice(data)
    smaller = [x for x in data if x < pivot]
    equal = [x for x in data if x == pivot]
    larger = [x for x in data if x > pivot]
    return quicksort(smaller) + equal + quicksort(larger)


if __name__ == "__main__":
    example = [5, 2, 9, 1, 7, 5, 2]
    print("Input :", example)
    print("Sorted:", quicksort(example))