from abc import ABC, abstractmethod
from typing import List

class SortingAlgorithm(ABC):
    """Abstract base class for sorting algorithms."""

    @abstractmethod
    def sort(self, data: List[int], ascending: bool = True) -> List[int]:
        """Sort a given list of integers."""
        pass

    def _validate_input(self, data: List[int]):
        """Validate input is a list of integers and size < 2*10^5."""
        if not all(isinstance(x, int) for x in data):
            raise ValueError("All elements must be integers")
        if len(data) > 2 * 10**5:
            raise ValueError("List size exceeds 2*10^5")
