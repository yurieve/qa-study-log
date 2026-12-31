# 실습 문제
## 1. 테스트 케이스 ID 'TC-001'~'TC-010' 출력하기 (f"TC-{i:03d}")
### f"TC-{i:03d}"는 숫자 i를 항상 3자리로 맞추고, 빈자리는 0으로 채워서 문자열에 넣는다는 의미
for i in range(1,11):
    print(f"TC-{i:03d}")



## 2. 응답 시간 목록 [120, 450, 980, 1500, 300]에서 1000ms를 넘는 값만 출력하기
response_time = [120, 450, 980, 1500, 300]
for time_1 in response_time:
    if time_1 <= 1000:
        continue
    print(time_1)
### 다르게 해보기
for time_2 in response_time:
    if time_2 > 1000:
        print(time_2)



## 3. 로그인 시도 최대 5회, 3번째에 성공하면 멈추고 '3회 만에 성공' 출력하기
### 횟수가 정해져 있으면 for, 조건이 바뀔 때까지 반복하면 while
login_try = 0
while login_try < 5:
    login_try = login_try + 1
    if login_try == 3:
        print('3회 만에 성공')
        break



## 4. 1~100 중 3의 배수가 몇 개인지 세기
mutiple_count = 0
for th_count in range(1,101):
    if th_count % 3 == 0:
        mutiple_count += 1
print(f"3의 배수 개수: {mutiple_count}")



## 5. ['PASS','FAIL','PASS','SKIP','FAIL']에서 PASS·FAIL·SKIP 개수를 각각 세기
each_pass = 0
each_fail = 0
each_skip = 0
unknown_count = 0
result = ['PASS','FAIL','PASS','SKIP','FAIL','dd']
for me in result:
    if me == 'PASS':
        each_pass += 1
    elif me == 'FAIL':
        each_fail += 1
    elif me == 'SKIP':
        each_skip += 1
    else:
        unknown_count += 1
        print(f'알 수 없는 결과 : {me}')
print(f'PASS: {each_pass}, FAIL: {each_fail}, SKIP: {each_skip}')
    