그린컴퓨터파이썬훈련 = {


}


그린컴퓨터파이썬훈련["훈련명"] = "파이썬시각화"
그린컴퓨터파이썬훈련["시간"] = "오후 7시"
그린컴퓨터파이썬훈련["훈련명"] = "파이썬기초 훈련"
# print(그린컴퓨터파이썬훈련)

combined_data = {}

for key, value in 그린컴퓨터파이썬훈련.items():
   combined_data[key] = value
# print(f"잘 옮겨졌나??? {combined_data}")

# 선언예시
user_profile = {
   "name" : "홍길동",
   "age" : 30,
   "skills" : ["python", "web"]
}

# 조회 예시
print(user_profile["name"]) # 출력 : 홍길동

# 문제 : home 이라는 키에 신도림이라는 값을 넣어주세요.
user_profile["home"] = "신도림"

# 문제 : age 키의 값을 40으로 수정해주세요.
user_profile["age"] += 10
# 문제 : skills 에 App추가해주세요.
user_profile["skills"].append("App")

print(user_profile)

for i in range(1, 51):
   if i % 2 == 0:
      print(i) # 숫자 i 를 출력해라

