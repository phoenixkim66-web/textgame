class text_game:
    def __init__(self):
         self.hp = 10
         self.money = 10000
         self.level = 1
         self.location = "연대앞 버스정류장"
         self.bag = []
         self.map = { 
    "연대앞 버스정류장": {"북": "공학원", "동": "정문"},
    "정문": {"북": "백양로1", "서": "연대앞 버스정류장", "동": "스타벅스"},
    "스타벅스": {"북":"공터1", "서": "정문", "동": "세브란스병원 버스정류장"},
    "세브란스병원 버스정류장": {"북":"암병원", "서": "스타벅스"},
    "공학원": {"북": "공학관", "동": "백양로1", "남": "연대앞 버스정류장"},
    "백양로1": {"북": "백양로2", "서": "공학원", "동": "공터1", "남": "정문"},
    "공터1": {"북": "백주년기념관", "서": "백양로1", "동": "암병원", "남": "스타벅스"},
    "암병원": {"북":"안과병원", "서": "공터1", "동":"의과대학", "남": "세브란스병원 버스정류장"},
    "의과대학": {"북": "제중관", "서": "암병원"},
    "공학관": {"북": "체육관", "동": "백양로2", "남": "공학원"},
    "백양로2": {"북": "백양로3", "서": "공학관", "동": "백주년기념관", "남": "백양로1"},
    "백주년기념관": {"북": "공터2", "서": "백양로2", "동": "안과병원", "남": "공터1"},
    "안과병원": {"북": "광혜원", "서": "백주년기념관", "동": "제중관", "남": "암병원"},
    "제중관": {"북": "어린이병원", "서": "안과병원", "남": "의과대학"},
    "체육관": {"북": "중앙도서관", "동": "백양로3", "남": "공학관"},
    "백양로3": {"북": "독수리상", "서": "체육관", "동": "공터2", "남": "백양로2"},
    "공터2": {"북": "학생회관", "서": "백양로3", "동": "광혜원", "남": "백주년기념관"},
    "광혜원": {"북": "루스채플", "서": "공터2", "동": "어린이병원", "남": "안과병원"},
    "어린이병원": {"북": "재활병원", "서": "광혜원", "동": "세브란스병원", "남": "제중관"},
    "세브란스병원": {"북": "치과대학", "서": "어린이병원"},
    "중앙도서관": {"북": "백양관", "동": "독수리상", "남": "체육관"},
    "독수리상": {"북": "백양로5", "서": "중앙도서관", "동": "학생회관", "남": "백양로3"},
    "학생회관": {"북": "대강당", "서": "독수리상", "동": "루스채플", "남": "공터2"},
    "루스채플": {"북": "음악관", "서": "학생회관", "동": "재활병원", "남": "광혜원"},
    "재활병원": {"북": "알렌관", "서": "루스채플", "동": "치과대학", "남": "어린이병원"},
    "치과대학": {"북": "ABMRC", "서": "재활병원", "남": "세브란스병원"},
    "백양관": {"동": "백양로5", "남": "중앙도서관"},
    "백양로5": {"서": "백양관", "동": "대강당", "남": "독수리상"},
    "대강당": {"서": "백양로5", "동": "음악관", "남": "학생회관"},
    "음악관": {"서": "대강당", "동": "알렌관", "남": "루스채플"},
    "알렌관": {"북": "새쳐년관", "서": "음악관", "동": "ABMRC", "남": "재활병원"},
    "ABMRC": {"북": "이윤재관", "서": "알렌관", "남": "치과대학"},
    "새쳐년관": {"동": "이윤재관", "남": "알렌관"},
    "이윤재관": {"서": "새쳐년관", "남": "ABMRC"}
    }

    
    def start(self):
        print("송도생활을 마치고 신촌에 처음 도착했다.연대앞 버스정류장이다.")
        while True: 
            print("1.상태")
            print("2.이동")
            print("3.구매,판매,임무")
            print("4.임무목록")
            print("5.가방보기")
            print("6.저장,불러오기")
            print("7.난이도")
            self.menu = int(input("메뉴를 선택하세요: "))
            if self.menu == 1:
                self.show_state()
            elif self.menu == 2:
                self.move()
            elif self.menu == 3:
                self.buy_sell_mission()
            elif self.menu == 4:
                self.mission_list()
            elif self.menu == 5:
                self.show_bag()
            elif self.menu == 6:
                self.save()
            elif self.menu == 7:
                self.difficulty() 
            else:
                print("---잘못된 입력입니다. 다시 선택하세요.---")
                continue        
    
    
    def show_state(self):
        print(f"현재 위치: {self.location}")
        print(f"HP: {self.hp}")
        print(f"계좌 잔액: {self.money}")
        print("이동 가능 방향:")
        for d in self.map[self.location]:
            print(f"{d} → {self.map[self.location][d]}")

    
    def move(self):
        direction = input("이동할 방향을 입력하세요 (동, 서, 남, 북): ")
        if direction in self.map[self.location]:
            self.location = self.map[self.location][direction]
            self.hp -= self.level
            print(f"{self.location}으로 이동했다.")
            if self.hp <= 0:
                print("---HP가 0이 되었다. 게임 오버.---")
                exit()
            if self.location in ["학생회관", "스타벅스", "ABMRC"]:
                print("[구매 가능]")
            elif self.location in ["체육관", "공학관", "공학원", "재활병원", "어린이병원", "종합관", "노천극장",
        "중앙도서관", "백양관", "대강당", "백주년기념관", "안과병원", "암병원",
        "새천년관", "알렌관", "제중관", "의과대학", "치과대학", "세브란스병원"]:
                print("[판매 가능]")
        else:
            print("---그 방향은 막혔어.---")

   
    def buy_sell_mission(self):
        if self.location in ["학생회관", "스타벅스", "ABMRC"]:
            self.buy()
        elif self.location in [
        "체육관", "공학관", "공학원", "재활병원", "어린이병원", "종합관", "노천극장",
        "중앙도서관", "백양관", "대강당", "백주년기념관", "안과병원", "암병원",
        "새천년관", "알렌관", "제중관", "의과대학", "치과대학", "세브란스병원"]:
            self.sell()
        else:
            print("---여기서는 구매나 판매를 할 수 없다.---")        

    
    def buy(self):
        if self.location not in ["학생회관", "스타벅스", "ABMRC"]:
            print("---여기서는 구매할 수 없다.---")
            return
        print("1. 두쫀쿠")
        print("2. 카페라떼")
        print("3. 나가기")
        item_choice = input("선택: ")
        if item_choice == "1":
            if self.location == "학생회관":
                price = 5000
            else:
                price = 4000

            if self.money >= price:
                self.money -= price
                self.bag.append("두쫀쿠")
                print(f"[두쫀쿠를 구매했다. -{price}원, 통장잔액: {self.money}원]")
            else:
                print("돈이 부족하다.")
        elif item_choice == "2":
            if self.location == "학생회관":
                price = 3000
            else:
                price = 2000

            if self.money >= price:
                self.money -= price
                self.bag.append("카페라떼")
                print( f"[카페라떼를 구매했다. -{price}원, 통장잔액: {self.money}원]")
            else:
                print("---돈이 부족하다.---")
        elif item_choice == "3":
            print("나가기")

        else:
            print("---잘못된 입력입니다.---")
    
    
    def sell(self):
        if self.location not in [
        "체육관", "공학관", "공학원", "재활병원", "어린이병원", "종합관", "노천극장",
        "중앙도서관", "백양관", "대강당", "백주년기념관", "안과병원", "암병원",
        "새천년관", "알렌관", "제중관", "의과대학", "치과대학", "세브란스병원"
    ]:
            print("---여기서는 판매할 수 없다.---")
            return
        if len(self.bag) == 0:
            print("---팔 물건이 없다.---")
            return
        print("판매할 아이템을 선택하세요:")
        print("현재 가방:", self.bag)
        item_choice = input("선택: ")
        if item_choice in self.bag:
            if self.location in ["체육관", "공학관", "공학원", "재활병원", "어린이병원", "종합관", "노천극장"]:
                if item_choice == "두쫀쿠":
                    price = 7000
                elif item_choice == "카페라떼":
                    price = 4000
            else:
                if item_choice == "두쫀쿠":
                    price = 6000
                elif item_choice == "카페라떼":
                    price = 3000
            self.money += price
            self.bag.remove(item_choice)
            print(f"[{item_choice}를 판매했다. +{price}원, 통장잔액: {self.money}원]")
        else:
            print("---가방에 없는 아이템입니다.---")


    def mission_list(self):
        print("임무 목록")

    
    def show_bag(self):
        print("[가방]")
        if len(self.bag) == 0:
            print("---가방이 비어있다.---")
            return
        for i in range(len(self.bag)):
            print(f"{self.bag[i]}")
        print("나가기")
        choice = input("사용할 아이템을 선택하세요: ")
        if choice == "두쫀쿠":
            print("[두쫀쿠를 사용했다. HP가 10 회복된다.]")
            self.hp += 10
            self.bag.remove("두쫀쿠")
        elif choice == "카페라떼":
            print("[카페라떼를 사용했다. HP가 5 회복된다.]")
            self.hp += 5
            self.bag.remove("카페라떼")
        elif choice == "나가기":
            print("---가방을 닫았다.---")
        else:
            print("---잘못된 입력입니다. 가방을 닫습니다.---")


    def save(self):
        print("저장")

   
    def difficulty(self):
        print("---난이도 설정---")
        print("1. 쉬움")
        print("2. 보통")
        print("3. 어려움")
        self.choice = int(input("난이도를 선택하세요: "))
        if self.choice == 1:
            self.level = 0.5
        elif self.choice == 2:
            self.level = 1
        elif self.choice == 3:
            self.level = 2
        else:
            print("---잘못된 입력입니다. 기본 난이도로 설정됩니다.---")
            self.level = 1


game = text_game()
game.start()
