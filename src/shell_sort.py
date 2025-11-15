"""
Module: shell_sort
Implementation of the Shell Sort algorithm.
"""

from typing import List
from .sorting_base import SortingAlgorithm


class ShellSort(SortingAlgorithm):
    """Shell Sort algorithm implementation."""

    def sort(self, data: List[int], ascending: bool = True) -> List[int]:
        """
        Sort the list using Shell Sort.

        Args:
            data (List[int]): List of integers.
            ascending (bool): True for ascending, False for descending.

        Returns:
            List[int]: New sorted list.
        """
        self._validate_input(data)
        arr = data.copy()
        n = len(arr)
        gap = n // 2

        while gap > 0:
            for i in range(gap, n):
                temp = arr[i]
                j = i
                while j >= gap and ((arr[j - gap] > temp and ascending) or (arr[j - gap] < temp and not ascending)):
                    arr[j] = arr[j - gap]
                    j -= gap
                arr[j] = temp
            gap //= 2

        return arr
