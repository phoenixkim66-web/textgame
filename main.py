import pickle
import sys

msg_count = 1

def p_print(msg):
    global msg_count
    print(f"[{msg_count}] {msg}")
    msg_count += 1

def p_input(prompt):
    global msg_count
    res = input(f"[{msg_count}] {prompt}")
    msg_count += 1
    return res

class Quest:
    def __init__(self, location_name, description):
        self.location_name = location_name
        self.description = description

class Place:
    def __init__(self, location_name, event_info=""):
        self.location_name = location_name
        self.event_info = event_info
        self.can_buy = location_name in ["학생회관", "스타벅스", "ABMRC"]
        self.can_sell = location_name in [
            "체육관", "공학관", "공학원", "재활병원", "어린이병원", "종합관", "노천극장",
            "중앙도서관", "백양관", "대강당", "백주년기념관", "안과병원", "암병원",
            "새천년관", "알렌관", "제중관", "의과대학", "치과대학", "세브란스병원"
        ]

class Player:
    def __init__(self):
        self.hp = 10
        self.money = 10000
        self.level = float(1)
        self.location = "연대앞 버스정류장"
        self.bag = []
        self.missions = {} 
        self.visited = []
        self.clear1 = False
        self.clear2 = False

    def print_status(self, game_map):
        p_print(f"현재 위치: {self.location}")
        p_print(f"HP: {self.hp}")
        p_print(f"계좌 잔액: {self.money}원")
        directions = game_map[self.location]
        p_print(f"이동 가능 방향: {', '.join(f'{d} → {loc}' for d, loc in directions.items())}")
    
    def move(self, direction, game_map, places):
        if direction in game_map[self.location]:
            self.location = game_map[self.location][direction]
            self.hp -= self.level            
            some_event = ""
            if self.location in ["정문", "독수리상", "이윤재관"]: 
                some_event = " [임무]"
            elif places[self.location].can_buy: 
                some_event = " [구매]"
            elif places[self.location].can_sell: 
                some_event = " [판매]"            
            p_print(f"{self.location}으로 이동했다.{some_event}")           
            if self.location not in self.visited:
                self.visited.append(self.location)
            if places[self.location].event_info:
                p_print(f"[{places[self.location].event_info}]")
            if self.hp <= 0:
                p_print("---HP가 0이 되어 게임 오버되었습니다.---")
                sys.exit()
        else:
            p_print("---그 방향은 막혔습니다.---")

class TextGame:
    def __init__(self):
        self.player = Player()
        self.map_data = { 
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
            "백양관": {"북": "종합관", "동": "백양로5", "남": "중앙도서관"},
            "백양로5": {"북": "본관", "서": "백양관", "동": "대강당", "남": "독수리상"},
            "대강당": {"북": "경영관", "서": "백양로5", "동": "음악관", "남": "학생회관"},
            "음악관": {"북": "노천극장", "서": "대강당", "동": "알렌관", "남": "루스채플"},
            "알렌관": {"북": "새천년관", "서": "음악관", "동": "ABMRC", "남": "재활병원"},
            "ABMRC": {"북": "이윤재관", "서": "알렌관", "남": "치과대학"},
            "종합관": {"동": "본관", "남": "백양관"},
            "본관": {"서": "종합관", "동": "경영관", "남": "백양로5"},
            "경영관": {"서": "본관", "동": "노천극장", "남": "대강당"},
            "노천극장": {"서": "경영관", "동": "새천년관", "남": "음악관"},
            "새천년관": {"서": "노천극장", "동": "이윤재관", "남": "알렌관"},
            "이윤재관": {"서": "새천년관", "남": "ABMRC"}
        }
        self.load_external_data()

    def load_external_data(self):
        try:
            with open("data.pkl", "rb") as f:
                data = pickle.load(f)
            self.events = data["events"]
            self.answers = data["answers"]
        except:
            self.events = {"중앙도서관": "자리를 점유하고 비켜주지 않는 학생이 있다.","공터2": "음식물 쓰레기가 부패하고 있다."}
            self.answers = {"교내 부조리 수사": "중앙도서관","교내 위생사건 수사": "공터2"}

        self.places = {name: Place(name, self.events.get(name, "")) for name in self.map_data}

    def start(self):
        p_print("송도생활을 마치고 신촌에 처음 도착했다. 연대앞 버스정류장이다.")
        while True:
            cmd = p_input("입력: ")
            if cmd == "상태": 
                self.player.print_status(self.map_data)
            elif cmd in ["동", "서", "남", "북"]: 
                self.player.move(cmd, self.map_data, self.places)
            elif cmd == "구매": 
                self.buy_logic()
            elif cmd == "판매": 
                self.sell_logic()
            elif cmd == "임무": 
                self.mission_logic()
            elif cmd == "임무목록": 
                self.show_missions()
            elif cmd == "가방": 
                self.bag_logic()
            elif cmd == "난이도":
                self.set_difficulty()
            elif cmd == "저장": 
                self.save_game()
            elif cmd == "불러오기": 
                self.load_game()
            elif cmd == "종료":
                p_print("게임을 종료합니다.")
                break
            else: p_print("---잘못된 입력입니다.---")

    def set_difficulty(self):
        p_print(" 1. 쉬움(1) 2. 보통(2) 3. 어려움(3)")
        choice = p_input("난이도 선택: ")
        if choice == "1": 
            self.player.level = float(0.5)
        elif choice == "2": 
            self.player.level = float(1)
        elif choice == "3": 
            self.player.level = float(2)
        p_print(f"난이도가 설정되었습니다. (현재 HP 감소량: {self.player.level})")

    def buy_logic(self):
        loc = self.player.location
        if not self.places[loc].can_buy:
            p_print("---여기서는 구매할 수 없습니다.---")
            return
        if loc == "학생회관":
            p1, p2 = 5000, 3000
        else:
            p1, p2 = 4000, 2000
        p_print(f"1) 두쫀쿠: {p1}원 2) 카페라떼: {p2}원 3) 종료")
        choice = p_input("선택: ")
        if choice == "1":
            if self.player.money >= p1:
                self.player.money -= p1
                self.player.bag.append("두쫀쿠")
                p_print(f"두쫀쿠 구매 완료. 잔액: {self.player.money}원")
            else: p_print("돈이 부족합니다.")
        elif choice == "2":
            if self.player.money >= p2:
                self.player.money -= p2
                self.player.bag.append("카페라떼")
                p_print(f"카페라떼 구매 완료. 잔액: {self.player.money}원")
            else: p_print("돈이 부족합니다.")
    
    def sell_logic(self):
        loc = self.player.location
        if not self.places[loc].can_sell:
            p_print("---여기서는 판매할 수 없습니다.---")
            return
        if not self.player.bag:
            p_print("---팔 물건이 없습니다.---")
            return
        p_print(f"가방: {self.player.bag}")
        item = p_input("판매할 아이템 이름: ")
        if item in self.player.bag:
            special_sell_places = ["체육관", "공학관", "공학원", "재활병원", "어린이병원", "종합관", "노천극장"]
            if loc in special_sell_places:
                price = 7000 if item == "두쫀쿠" else 4000
            else:
                price = 6000 if item == "두쫀쿠" else 3000
            self.player.money += price
            self.player.bag.remove(item)
            p_print(f"{item}을 {price}원에 판매했습니다. 잔액: {self.player.money}원")
        else:
            p_print("가방에 해당 아이템이 없습니다.")
    
    def mission_logic(self):
        loc = self.player.location
        if loc == "정문":
            if "독수리상 가기" not in self.player.missions:
                self.player.missions["독수리상 가기"] = Quest("독수리상 가기", "정보를 알아보자.")
                p_print("신규 임무: 독수리상에서 정보를 얻자.")
        elif loc == "독수리상":
            if "독수리상 가기" in self.player.missions:
                del self.player.missions["독수리상 가기"]
                p_print("임무 완료: 독수리상 도착!")
                self.player.missions["교내 부조리 수사"] = Quest("교내 부조리 수사", "현장을 찾아 본관에 보고.")
                self.player.missions["교내 위생사건 수사"] = Quest("교내 위생사건 수사", "원인을 찾아 세브란스에 보고.")
                p_print("[임무목록]에 수사 임무가 추가되었습니다.")
        elif loc == "본관":
            if "교내 부조리 수사" in self.player.missions:
                if self.answers["교내 부조리 수사"] not in self.player.visited:
                    p_print("아직 단서를 찾지 못했다. 먼저 현장을 조사하라.")
                    return
                ans = p_input("부조리는 어디에서 발생했나?: ")
                if ans == self.answers["교내 부조리 수사"]:
                    p_print("부조리 수사 완료!")
                    del self.player.missions["교내 부조리 수사"]; self.player.clear1 = True
                else: p_print("틀렸습니다.")
        elif loc == "세브란스병원":
            if "교내 위생사건 수사" in self.player.missions:
                if self.answers["교내 위생사건 수사"] not in self.player.visited:
                    p_print("아직 원인을 찾지 못했다. 먼저 현장을 조사하라.")
                    return
                ans = p_input("위생사건의 원인은 어디인가?: ")
                if ans == self.answers["교내 위생사건 수사"]:
                    p_print("위생사건 수사 완료!")
                    del self.player.missions["교내 위생사건 수사"]; self.player.clear2 = True
                else: p_print("틀렸습니다.")
        elif loc == "이윤재관":
            if self.player.clear1 and self.player.clear2:
                p_print("모든 임무 해결! 게임 종료!"); sys.exit()
            else: p_print("남은 임무가 있습니다.")

    def show_missions(self):
        p_print("---현재 임무 목록---")
        if not self.player.missions: p_print("없음")
        for m in self.player.missions: p_print(f"- {m}")

    def bag_logic(self):
        if not self.player.bag:
            p_print("가방이 비어있습니다.")
            return
        p_print(f"보유 아이템: {self.player.bag}")
        item = p_input("사용할 아이템(종료는 'x'): ")
        if item == "두쫀쿠":
            self.player.hp += 10
            self.player.bag.remove(item)
            p_print("두쫀쿠를 사용해 HP가 10 회복되었습니다.")
        elif item == "카페라떼":
            self.player.hp += 5
            self.player.bag.remove(item)
            p_print("카페라떼를 사용해 HP가 5 회복되었습니다.")
        elif item == "x":
            p_print("아이템 사용을 종료합니다.")
        else:
            p_print("가방에 해당 아이템이 없습니다.")

    def save_game(self):
        with open("savefile.pkl", "wb") as f:
            pickle.dump(self.player, f)
        p_print("---게임이 저장되었습니다.---")

    def load_game(self):
        try:
            with open("savefile.pkl", "rb") as f:
                self.player = pickle.load(f)
            p_print("---게임을 불러왔습니다.---")
        except FileNotFoundError:
            p_print("저장된 파일이 없습니다.")

if __name__ == "__main__":
    game = TextGame()
    game.start()