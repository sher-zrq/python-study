# coding=utf-8
"""
Author:瑞琪
Time:2026/1/6 14:17
"""
import requests

#1.组建接口的url地址
url = 'http://49.233.201.254:8080/cms/manage/loginJump.do'
#2.组建接口地址的data(入参)
data = {'userAccount': 'admin', 'loginPwd': '123456'}
#3.组建接口的请求头信息
headers = {'Content-Type': 'application/x-www-form-urlencoded'}
#4.发送接口请求，获取响应信息
response = requests.post(url, data=data, headers=headers)
cookies = response.cookies
print(cookies)
result = response.json()
print(result)


#2.查寻接口
url1 = 'http://49.233.201.254:8080/cms/manage/queryUserList.do'
data = {'startCrestartCreateDateateDate':'','endCreateDate':'','searchValue':'777','page':'1'}
headers = {'Content-Type': 'application/x-www-form-urlencoded'}
response1 = requests.post(url1, data=data, headers=headers,cookies=cookies)
result1 = response1.text
print(result1)



