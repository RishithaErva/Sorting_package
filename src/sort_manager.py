"""
Module: sort_manager
Factory class to select and execute sorting algorithms.
"""

from typing import List
from .bubble_sort import BubbleSort
from .selection_sort import SelectionSort
from .quick_sort import QuickSort
from .merge_sort import MergeSort
from .shell_sort import ShellSort



class SortManager:
    """Manager class to call different sorting algorithms."""

    def __init__(self):
        """Initialize available sorting algorithms."""
        self.algorithms = {
            "bubble": BubbleSort(),
            "selection": SelectionSort(),
            "quick": QuickSort(),
            "merge": MergeSort()
            "shell" = ShellSort()
        }

    def sort(self, data: List[int], algorithm: str, ascending: bool = True) -> List[int]:
        """
        Sort data using the specified algorithm.

        Args:
            data (List[int]): List of integers.
            algorithm (str): Algorithm name ('bubble', 'selection', 'quick', 'merge').
            ascending (bool): True for ascending, False for descending.

        Returns:
            List[int]: New sorted list.

        Raises:
            ValueError: If algorithm name is invalid.
        """
        if algorithm not in self.algorithms:
            raise ValueError(f"Algorithm '{algorithm}' not found")
        return self.algorithms[algorithm].sort(data, ascending)
