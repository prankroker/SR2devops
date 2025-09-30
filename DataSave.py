from abc import ABC, abstractmethod

class DataSave(ABC):
    def __init__(self,data,filename):
        self.data = data
        self.filename = filename

    @abstractmethod
    def save(self):
        pass