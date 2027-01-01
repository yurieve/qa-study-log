# 실습 문제
## 1. 기기 목록 리스트를 만들고 추가·삭제·정렬한 뒤 개수 출력하기
device_list = ['Galaxy 1', 'Galaxy 2', 'iPhone 2', 'iPhone 3', 'iPhone 1']
device_list.append('Galaxy 3')
device_list.append('Galaxy 4')
device_list.remove('Galaxy 4')
device_list.sort()
print(device_list)
print(len(device_list))



## 2. 결함 1건을 딕셔너리로 만들기 (id, title, severity, status) → status를 'Closed'로 바꾸기
dic_issue = {'id' : '0101', 'title':'이슈', 'severity':'Major','status':'Open'}
print(dic_issue)
dic_issue['status'] = 'Closed'
print(dic_issue)



## 3. 결함 딕셔너리 5개를 리스트에 담고, severity가 'Critical'인 결함의 id만 출력하기
list_dic_issue = [
    {'id' : '0102', 'title':'이슈2', 'severity':'Major','status':'Open'},
    {'id' : '0103', 'title':'이슈3', 'severity':'Minor','status':'Resolved'},
    {'id' : '0104', 'title':'이슈4', 'severity':'Critical','status':'Open'},
    {'id' : '0105', 'title':'이슈5', 'severity':'Minor','status':'Reopen'},
    {'id' : '0106', 'title':'이슈6', 'severity':'Major','status':'Closed'},
]
for dic_issue_1 in list_dic_issue:
    if dic_issue_1['severity'] == 'Critical':
        print(f'id : {dic_issue_1['id']}')



## 4. 1-4의 5번 문제를 딕셔너리로 다시 풀기 → {'PASS': 2, 'FAIL': 2, 'SKIP': 1}
    ## 1-4) 5. ['PASS','FAIL','PASS','SKIP','FAIL']에서 PASS·FAIL·SKIP 개수를 각각 세기
result_list = ['PASS','FAIL','PASS','SKIP','FAIL']
result_dic = {'PASS': 0, 'FAIL': 0, 'SKIP': 0}
for count_1 in result_list:
    result_dic[count_1] += 1
print(result_dic)



## 5. 없는 키를 [ ]로 읽어 KeyError를 낸 뒤, get()으로 안전하게 바꾸기
dic_test = {'name' : 'Jason', 'age':'16', 'height':'170','address':'LA'}
print(dic_test.get('school'))