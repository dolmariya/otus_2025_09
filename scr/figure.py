from abc import ABC, abstractmethod


class Figure(ABC):

    @abstractmethod
    def get_area(self):
        pass

    @abstractmethod
    def get_perimeter(self):
        pass

    def add_area(self, figure):
        if isinstance(figure, Figure):
            return self.get_area() + figure.get_area()
        raise ValueError("Should be a Figure")











