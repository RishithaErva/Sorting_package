from typing import List
from .sorting_base import SortingAlgorithm

class QuickSort(SortingAlgorithm):
    def sort(self, data: List[int], ascending: bool = True) -> List[int]:
        self._validate_input(data)
        arr = data.copy()
        self._quick_sort(arr, 0, len(arr)-1, ascending)
        return arr

    def _quick_sort(self, arr, low, high, ascending):
        if low < high:
            pi = self._partition(arr, low, high, ascending)
            self._quick_sort(arr, low, pi-1, ascending)
            self._quick_sort(arr, pi+1, high, ascending)

    def _partition(self, arr, low, high, ascending):
        pivot = arr[high]
        i = low - 1
        for j in range(low, high):
            if (arr[j] <= pivot and ascending) or (arr[j] >= pivot and not ascending):
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        arr[i+1], arr[high] = arr[high], arr[i+1]
        return i+1
