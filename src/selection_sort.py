from typing import List
from .sorting_base import SortingAlgorithm

class SelectionSort(SortingAlgorithm):
    def sort(self, data: List[int], ascending: bool = True) -> List[int]:
        self._validate_input(data)
        arr = data.copy()
        n = len(arr)
        for i in range(n):
            idx = i
            for j in range(i+1, n):
                if (arr[j] < arr[idx] and ascending) or (arr[j] > arr[idx] and not ascending):
                    idx = j
            arr[i], arr[idx] = arr[idx], arr[i]
        return arr
