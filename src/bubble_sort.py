from typing import List
from .sorting_base import SortingAlgorithm

class BubbleSort(SortingAlgorithm):
    def sort(self, data: List[int], ascending: bool = True) -> List[int]:
        self._validate_input(data)
        arr = data.copy()
        n = len(arr)
        for i in range(n):
            for j in range(n-i-1):
                if (arr[j] > arr[j+1] and ascending) or (arr[j] < arr[j+1] and not ascending):
                    arr[j], arr[j+1] = arr[j+1], arr[j]
        return arr
