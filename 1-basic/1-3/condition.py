#num = input("숫자를 입력하세요: ")
#print(num)


# 실습 문제
## 1. 응답 코드가 200이면 'PASS', 아니면 'FAIL' 출력하기
res = 200
if res == 200:
    print("PASS")
else:
    print('FAIL')

## 2. 통과율이 95% 이상이면 '배포 가능', 80~95% '추가 확인', 80% 미만 '배포 보류' 출력하기
pas = 88
if pas >= 95:
    print("배포 가능")
elif 80 <= pas <= 95:
    print("추가 확인")
else:
    print("배포 보류")


## 3. 비밀번호 길이가 8~16자일 때만 '유효' 출력하기 → 7·8·16·17자로 실행한 결과를 주석으로 적기
pw = input("비밀번호를 입력하세요: ")
pw_length = len(pw)
if 8 <= pw_length <= 16:
    print('유효')
else:
    print('무효')
### 7 실행 > 무효
### 8 실행 > 유효
### 16 실행 > 유효
### 17 실행 > 무효



## 4. 심각도(Critical/Major/Minor)를 입력하면 처리 기한(1일/3일/7일), 그 외는 '확인 필요' 출력하기
pri = input("심각도를 입력해주세요: ")
a = "Critical"
b = "Major"
c = "Minor"
if pri == a:
    print(f"처리기한(1일)")
elif pri == b:
    print(f"처리기한(2일)")
elif pri == c:
    print(f"처리기한(3일)")
else:
    print('확인 필요')



## 5. 배터리 20% 이하이고 충전 중이 아니면 '저전력 경고' 출력하기 (and 사용) >> y/n 입력이 아니면 다시 입력할 수 있도록 수정
batt = int(input("현재 배터리를 입력해주세요: "))
charging = input('충전 중인가요? (y/n): ').strip().lower() 
    #.strip(): 앞뒤 공백을 지워요. " n "도 "n"으로 처리돼요.
    #.lower(): 대문자를 소문자로 바꿔요. N과 Y도 정상 입력으로 받아요.
if charging not in ('y', 'n'):
    print("잘못된 입력입니다. y 또는 n을 입력해주세요.")
elif batt <= 20 and charging == "n":
    print('저전력 경고')
else:
    print('정상')