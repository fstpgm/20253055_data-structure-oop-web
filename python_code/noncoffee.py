from menu import Menu

class Noncoffee(Menu):
    def __init__(self, name, price, quantity):
        super().__init__(name, price, quantity)
        
    def prepare(self): 
        print(f"[{self.name}] 신선한 과일과 얼음을 넣고 블렌더로 믹싱합니다.")