
from abc import ABC, abstractmethod
from typing import Any


class Iterator(ABC):
    @abstractmethod
    def hasNext(self) -> bool:
        pass

    @abstractmethod
    def next(self) -> Any:
        pass

class ArrayIterator(Iterator):
    def __init__(self):
        self.items = None
        self.position = None
    
    def ConcreteIterator(self, items: list[Any]):
        self.items = items
        self.position = 0
    
    def hasNext(self) -> bool:
        return self.position < len(self.items)
    
    def next(self) -> Any:
        if self.hasNext():
            item = self.items[self.position]
            self.position += 1
            return item
        return IndexError("No elements")

if __name__ == "__main__":
    items = [1, 2, 3, 4, 5]
    iterator = ArrayIterator()
    iterator.ConcreteIterator(items)
    
    for i in range(len(items) + 1):
        print(iterator.next())
    


