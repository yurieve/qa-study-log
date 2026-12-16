# 변수 만들기
device = "Galaxy"
a = 2
b = 3
c = a * b
d = 2.3
e = [1, 3, 5]

# type 으로 자료형 확인
print(c)
print(type(c))
print(type(d))
print(type(e))

# 산술 연산자 : + - * / //(몫) %(나머지) **
# 비교 연산자 : == != > <
print(a ** b) # a의 b제곱

# f-string 연습
print(f'{device} 테스트')
str_a = "I'm"
str_b = " human"
print(str_a + str_b)
print(f'I\'m human')



# 실습 문제
## 1. 기기명·OS 버전·빌드 번호를 변수에 담고 'Galaxy S24 / Android 14 / build 102' 형태로 출력하기
device = "Galaxy S25+"
devOS = "Android 14"
buildnum = "102"
print(f'{device} / {devOS} / {buildnum}')

## 2. 전체 TC 120개 중 통과 96개일 때 통과율(%)을 소수 첫째 자리까지 출력하기 (round 사용)
## 숫자를 원하는 자릿수로 반올림해 주는 내장 함수 : round(숫자, 자릿수)
pr = 96/120*100
print(f"통과율 : {round(pr, 1)}%")

## 3. 결함 37건을 5명이 나눌 때 1인당 몫과 나머지 출력하기 (//, %)
defect = 37
tester = 5
print(f'몫: {defect//tester}')
print(f'나머지: {defect%tester}')

## 4. "123"(문자열)과 123(숫자)의 type을 출력하고, int()로 바꿔서 더하기
ab = "123"
cd = 123
print(type(ab))
print(type(cd))
print(int(ab)+cd)

## 5. 응답 시간 850ms가 1000ms 이하인지 비교한 결과(True/False) 출력하기
res = 850
resp = 1000
result = res <= resp
print(bool(result))
print(result)