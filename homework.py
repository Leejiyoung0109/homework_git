#1번
name = "홍길동"
age = 20

if age >= 20:
    status = "성인"
else:
    status = "미성년자"

result = [name, status]

print(name + "은 " + status + "입니다.")

#2번
results = ["PASS", "FAIL", "PASS", "PASS", "FAIL"]

pass_count = 0
fail_count = 0

for r in results:
    if r == "PASS":
        pass_count += 1
    else:
        fail_count += 1

print("PASS:", pass_count)
print("FAIL:", fail_count)

#3번
user = {
    "id": "admin",
    "password": "1234",
    "is_active": True
}

input_id = "admin"
input_pw = "1234"

if input_id == user["id"] and input_pw == user["password"] and user["is_active"] == True:
    print("로그인 성공")
else:
    print("로그인 실패")

#4번
for dan in range(2, 10):
    print(dan, "단")
    for i in range(1, 10):
        print(dan, "x", i, "=", dan * i)
    print()