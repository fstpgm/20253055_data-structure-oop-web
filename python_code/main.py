from coffee import Coffee
from noncoffee import Noncoffee

if __name__ == "__main__":
    
    # 인스턴스 생성
    item1 = Coffee("아메리카노", 4500, 1, "에티오피아")
    item2 = Noncoffee("딸기 스무디", 6000, 1)
    item3 = Coffee("카페라떼", 5000, 3)

    order_list = [item1, item2, item3]

    total_price = 0
    
    print("--- 주문하신 메뉴를 준비합니다 ---")
    for item in order_list:
        item.prepare()
        subtotal = item.calculate_total()
        print(f"금액: {subtotal}원")
        print("-" * 30)
        total_price += subtotal

    print("="*30)
    print(f"총 결제 금액: {total_price}원")
    print("="*30)

