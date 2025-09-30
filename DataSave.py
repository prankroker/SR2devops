from abc import ABC, abstractmethod

class DataSave(ABC):
    @abstractmethod
    def save(self, data, filename):
        pass