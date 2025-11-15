import pytest
from src.sort_manager import SortManager

@pytest.fixture
def manager():
    return SortManager()

@pytest.mark.parametrize("alg", ["bubble", "selection", "quick", "merge", "shell"])
def test_sort_basic(manager, alg):
    data = [3, 1, 2]
    result = manager.sort(data, alg)
    assert result == [1, 2, 3]

@pytest.mark.parametrize("alg", ["bubble", "selection", "quick", "merge", "shell"])
def test_sort_descending(manager, alg):
    data = [3, 1, 2]
    result = manager.sort(data, alg, ascending=False)
    assert result == [3, 2, 1]

@pytest.mark.parametrize("alg", ["bubble", "selection", "quick", "merge", "shell"])
def test_sort_empty(manager, alg):
    assert manager.sort([], alg) == []

