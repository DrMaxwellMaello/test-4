
from abc import ABC, abstractmethod


class SortingStrategy(ABC):
    @abstractmethod
    def sort(self, array: list[int]):
        pass

class BubbleSortStrategy(SortingStrategy):
    def sort(self, array: list[int]):
        n = len(array)
        for i in range(n):
            for j in range(n - 1):
                if array[j] > array[j + 1]:
                    array[j], array[j + 1] = array[j + 1], array[j]

class QuickSortStrategy(SortingStrategy):
    def sort(self, array: list[int]):  
        self.quickSort(array, 0, len(array) - 1)
    
    def quickSort(self, array: list[int], low: int, high: int):
        if low < high:
            pivot = self.partition(array, low, high)
            self.quickSort(array, low, pivot - 1)
            self.quickSort(array, pivot + 1, high)

    def swap(self, array: list[int], i: int, j: int):
        array[i], array[j] = array[j], array[i]
    
    def partition(self, array: list[int], low: int, high: int) -> int:
        pivot = array[high]
        i = low
        for j in range(low, high):
            if array[j] < pivot:
                self.swap(array, i, j)
                i += 1
        self.swap(array, i, high)
        return i

class Sorter:
    def setStrategy(self, strategy: SortingStrategy):
        self.strategy = strategy
    
    def sortArray(self, array: list[int]):
        self.strategy.sort(array)

if __name__ == "__main__":
    sorter = Sorter()

    sorter.setStrategy(BubbleSortStrategy())
    array1 = [5, 3, 8, 4, 2]
    sorter.sortArray(array1)

    sorter.setStrategy(QuickSortStrategy())
    array2 = [5, 3, 8, 4, 2]
    sorter.sortArray(array2)


    print(array1)
    print()
    print(array2)