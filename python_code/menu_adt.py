from abc import ABC, abstractmethod

class MenuADT(ABC):
    @property
    @abstractmethod
    def name(self):
        pass

    @property
    @abstractmethod
    def price(self):
        pass

    @property
    @abstractmethod
    def quantity(self): 
        pass

    @abstractmethod
    def prepare(self): # 준비 과정
        pass

    @abstractmethod
    def calculate_total(self): # 총액 계산
        pass