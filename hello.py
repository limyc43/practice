# 숫자형
a = 10        # 정수
b = 3.14      # 실수
# 문자열
name = "영찬"
# 불리언
is_ready = True
print(a, b, name, is_ready)

x = 10
y = 3

print(x + y)  # 덧셈
print(x - y)  # 뺄셈
print(x * y)  # 곱셈
print(x / y)  # 나눗셈(실수)
print(x // y) # 나눗셈(정수 몫)
print(x % y)  # 나머지
print(x ** y) # 거듭제곱

text = "Hello Python"
print(text.lower())   # 소문자
print(text.upper())   # 대문자
print(text[0])        # 첫 번째 글자
print(text[0:5])      # 슬라이싱

age = 20

if age >= 18:
    print("성인입니다")
else:
    print("미성년자입니다")

# for 반복문
for i in range(5):
    print("반복:", i)

# while 반복문
count = 0
while count < 3:
    print("while 반복:", count)
    count += 1