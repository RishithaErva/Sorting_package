from typing import List
from .sorting_base import SortingAlgorithm

class MergeSort(SortingAlgorithm):
    def sort(self, data: List[int], ascending: bool = True) -> List[int]:
        self._validate_input(data)
        arr = data.copy()
        self._merge_sort(arr, ascending)
        return arr

    def _merge_sort(self, arr, ascending):
        if len(arr) > 1:
            mid = len(arr)//2
            L = arr[:mid]
            R = arr[mid:]

            self._merge_sort(L, ascending)
            self._merge_sort(R, ascending)

            i = j = k = 0
            while i < len(L) and j < len(R):
                if (L[i] <= R[j] and ascending) or (L[i] >= R[j] and not ascending):
                    arr[k] = L[i]
                    i += 1
                else:
                    arr[k] = R[j]
                    j += 1
                k += 1
            while i < len(L):
                arr[k] = L[i]
                i += 1
                k += 1
            while j < len(R):
                arr[k] = R[j]
                j += 1
                k += 1
