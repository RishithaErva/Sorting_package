from typing import List
from .bubble_sort import BubbleSort
from .selection_sort import SelectionSort
from .quick_sort import QuickSort
from .merge_sort import MergeSort

class SortManager:
    def __init__(self):
        self.algorithms = {
            "bubble": BubbleSort(),
            "selection": SelectionSort(),
            "quick": QuickSort(),
            "merge": MergeSort()
        }

    def sort(self, data: List[int], algorithm: str, ascending: bool = True) -> List[int]:
        if algorithm not in self.algorithms:
            raise ValueError(f"Algorithm '{algorithm}' not found")
        return self.algorithms[algorithm].sort(data, ascending)
