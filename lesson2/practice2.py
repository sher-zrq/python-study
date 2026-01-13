# coding=utf-8
"""
Author:瑞琪
Time:2026/1/6 15:57
"""
import requests


#封装
class Cms_api():
    def __init__(self):
        self.session = requests.session()

    def login(self):
        self.url1 = 'http://49.233.201.254:8080/cms/manage/loginJump.do'
        self.data1 = {'userAccount': 'admin', 'loginPwd': '123456'}
        self.headers = {'Content-Type': 'application/x-www-form-urlencoded'}
        response = self.session.post(self.url1, data=self.data1, headers=self.headers)
        result1 = response.json()
        print(result1)

    def search_user(self):
        self.url2 = 'http://49.233.201.254:8080/cms/manage/queryUserList.do'
        self.headers = {'Content-Type': 'application/x-www-form-urlencoded'}
        self.data2 = {'startCrestartCreateDateateDate':'','endCreateDate':'','searchValue':'2842250186@qq.com','page':'1'}
        response1 = self.session.post(self.url2, data=self.data2, headers=self.headers)
        result2 = response1.json()
        print(result2)
        sid = result2.get('model', {}).get('userList', [{}])[0].get('id')
        return sid

    def add_user(self):
        self.url3 = 'http://49.233.201.254:8080/cms/manage/saveSysUser.do'
        self.headers = {'Content-Type': 'application/x-www-form-urlencoded'}
        self.data3 = {'userName':'zrq','userSex':'1','userMobile':'15700010000','userEmail':'2842250186@qq.com','userAccount':'zrq','loginPwd':'123456','confirmPwd':'123456'}
        response3 = self.session.post(self.url3, data=self.data3, headers=self.headers)
        result3 = response3.json()
        print(result3)

    def change_password(self,sid):
        self.url4 = 'http://49.233.201.254:8080/cms/manage/updateLoginPwd.do'
        self.headers = {'Content-Type': 'application/x-www-form-urlencoded'}
        self.data4 = {'id':sid,'loginPwd':'654321','loginPwd2':'654321'}
        response4 = self.session.post(self.url4, data=self.data4, headers=self.headers)
        result4 = response4.json()
        print(result4)

    def change_userinfo(self,sid):
        self.url5 = 'http://49.233.201.254:8080/cms/manage/saveSysUser.do'
        self.headers = {'Content-Type': 'application/x-www-form-urlencoded'}
        self.data5 = self.data3 = {'id':sid,'userName':'zhouruiqi','userSex':'1','userMobile':'15700010032','userEmail':'2842250186@qq.com','userAccount':'zhouruiqi','loginPwd':'123456','confirmPwd':'123456'}
        response5 = self.session.post(self.url5, data=self.data5, headers=self.headers)
        result5 = response5.json()
        print(result5)


    def delete_user(self,sid):
        self.url6 = 'http://49.233.201.254:8080/cms/manage/deleteByIds.do'
        self.headers = {'Content-Type': 'application/x-www-form-urlencoded'}
        self.data6 = {'ids':sid}
        response6 = self.session.post(self.url6, data=self.data6, headers=self.headers)
        result6 = response6.json()
        print(result6)


if __name__ == '__main__':
    c = Cms_api()
    c.login()
    c.add_user()
    sid = c.search_user()
    c.change_password(sid)
    c.change_userinfo(sid)
    c.delete_user(sid)