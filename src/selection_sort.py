"""
Module: selection_sort
Implementation of the Selection Sort algorithm.
"""

from typing import List
from .sorting_base import SortingAlgorithm


class SelectionSort(SortingAlgorithm):
    """Selection Sort algorithm implementation."""

    def sort(self, data: List[int], ascending: bool = True) -> List[int]:
        """
        Sort the list using Selection Sort.

        Args:
            data (List[int]): List of integers.
            ascending (bool): True for ascending, False for descending.

        Returns:
            List[int]: New sorted list.
        """
        self._validate_input(data)
        arr = data.copy()
        n = len(arr)
        for i in range(n):
            index = i
            for j in range(i + 1, n):
                if (arr[j] < arr[index] and ascending) or (arr[j] > arr[index] and not ascending):
                    index = j
            arr[i], arr[index] = arr[index], arr[i]
        return arr
