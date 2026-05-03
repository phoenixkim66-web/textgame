import pickle

data = {
    "events": {
        "중앙도서관": "자리를 점유하고 비켜주지 않는 학생이 있다.",
        "공터2": "음식물 쓰레기가 부패하고 있다."
    },
    "answers": {
        "부조리 수사": "중앙도서관",
        "식중독 수사": "공터2"
    }
}

with open("data.pkl", "wb") as f:
    pickle.dump(data, f)

print("파일 생성 완료")