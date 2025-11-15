"""
Module: sorting_base
Defines the abstract base class for all sorting algorithms.
"""

from abc import ABC, abstractmethod
from typing import List


class SortingAlgorithm(ABC):
    """Abstract base class defining the interface for sorting algorithms."""

    @abstractmethod
    def sort(self, data: List[int], ascending: bool = True) -> List[int]:
        """
        Sort a list of integers.

        Args:
            data (List[int]): List of integers to sort.
            ascending (bool): True for ascending, False for descending.

        Returns:
            List[int]: New sorted list.
        """
        pass

    def _validate_input(self, data: List[int]):
        """
        Validate input list.

        Args:
            data (List[int]): List of integers.

        Raises:
            ValueError: If list contains non-integers or exceeds 2*10^5 elements.
        """
        if not all(isinstance(x, int) for x in data):
            raise ValueError("All elements must be integers")
        if len(data) > 2 * 10**5:
            raise ValueError("List size exceeds 2*10^5")
