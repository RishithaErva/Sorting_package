"""
Module: merge_sort
Implementation of the Merge Sort algorithm.
"""

from typing import List
from .sorting_base import SortingAlgorithm


class MergeSort(SortingAlgorithm):
    """Merge Sort algorithm implementation."""

    def sort(self, data: List[int], ascending: bool = True) -> List[int]:
        """
        Sort the list using Merge Sort.

        Args:
            data (List[int]): List of integers.
            ascending (bool): True for ascending, False for descending.

        Returns:
            List[int]: New sorted list.
        """
        self._validate_input(data)
        arr = data.copy()
        self._merge_sort(arr, ascending)
        return arr

    def _merge_sort(self, arr: List[int], ascending: bool):
        """Recursive Merge Sort helper."""
        if len(arr) > 1:
            mid = len(arr) // 2
            left_half = arr[:mid]
            right_half = arr[mid:]

            self._merge_sort(left_half, ascending)
            self._merge_sort(right_half, ascending)

            i = j = k = 0
            while i < len(left_half) and j < len(right_half):
                if (left_half[i] <= right_half[j] and ascending) or (left_half[i] >= right_half[j] and not ascending):
                    arr[k] = left_half[i]
                    i += 1
                else:
                    arr[k] = right_half[j]
                    j += 1
                k += 1

            while i < len(left_half):
                arr[k] = left_half[i]
                i += 1
                k += 1

            while j < len(right_half):
                arr[k] = right_half[j]
                j += 1
                k += 1
