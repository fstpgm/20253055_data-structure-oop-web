from menu import Menu

class Coffee(Menu):
    def __init__(self, name, price,quantity, bean_type="하우스 블렌드"):
        super().__init__(name, price,quantity) 
        self.bean_type = bean_type

    def prepare(self): 
        print(f"[{self.name}] {self.bean_type} 원두를 그라인딩하여 에스프레소를 추출합니다.")