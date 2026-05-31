from menu_adt import MenuADT

class Menu(MenuADT):
    def __init__(self, name, price, quantity):
        self.__name = name 
        self.__price = price      
        self.__quantity = quantity 
        self._category = "General" 

    @property
    def name(self): return self.__name 

    @property
    def price(self): return self.__price

    @property
    def quantity(self): return self.__quantity

    @price.setter
    def price(self, value): 
        if value < 0:
            print("[에러] 가격은 0원보다 작을 수 없습니다.")
        else:
            self.__price = value

    @quantity.setter
    def quantity(self, value): 
        if value < 0:
            print("[에러] 수량은 0보다 작을 수 없습니다.")
        else:
            self.__quantity = value
            
    def calculate_total(self):
        return self.__price * self.__quantity

    def prepare(self):
        print(f"[{self.name}] 메뉴를 준비 중입니다...")