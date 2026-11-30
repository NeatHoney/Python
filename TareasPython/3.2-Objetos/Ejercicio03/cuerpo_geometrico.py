from abc import ABC, abstractmethod


class CuerpoGeometrico(ABC):
    @abstractmethod
    def superficie(self):
        pass

    @abstractmethod
    def volumen(self):
        pass
