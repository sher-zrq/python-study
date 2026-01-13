# coding=utf-8
"""
Author:瑞琪
Time:2025/12/30 10:49
"""
from selenium import webdriver
from time import *

class Cms():
    def __init__(self):
        '''
        进入 网站
        '''
        self.driver = webdriver.Chrome()
        self.driver.get("http://49.233.201.254:8080/cms/manage/login.do")
        self.driver.maximize_window()
        self.driver.implicitly_wait(30)

    def login(self):
        '''
        登录操作，账户：admin，密码:123456
        :return:
        '''
        self.driver.find_element_by_id('userAccount').send_keys("admin")
        self.driver.find_element_by_id('loginPwd').send_keys("123456")
        self.driver.implicitly_wait(30)
        sleep(2)
        self.driver.find_element_by_id("loginBtn").click()
        self.driver.implicitly_wait(30)
        sleep(2)

    def into_default_usermanager_window(self):
        '''
        进入用户管理页面
        :return:
        '''
        self.driver.switch_to.default_content()
        self.driver.find_element_by_id('menu-user').click()
        self.driver.find_element_by_xpath('/html/body/div/aside/div/dl[1]/dd/ul/li[1]').click()
        self.driver.implicitly_wait(30)
        sleep(2)

    def select_user(self,userinfo):
        '''
        用户查找
        :param userinfo: 用户名称或者电话或者邮箱
        :return:
        '''
        iframe_ma = self.driver.find_elements_by_xpath('/html/body/div/section/div[2]/div[2]/iframe')
        self.driver.switch_to.frame(iframe_ma[0])
        self.driver.implicitly_wait(30)
        sleep(2)
        self.driver.find_element_by_id('searchValue').send_keys(userinfo)
        self.driver.implicitly_wait(30)
        sleep(2)
        self.driver.find_element_by_id("searchBtn").click()
        self.driver.implicitly_wait(30)
        sleep(2)
        self.driver.find_element_by_xpath('/html/body/nav/a').click()
        sleep(2)

    def add_user(self,name,sex,tel,email,account,pwd):
        '''
        添加用户
        :param name: 用户名
        :param sex: 性别：0表示女，1表示男
        :param tel: 手机号
        :param email: 邮箱号
        :param account: 登录账户
        :param pwd: 密码
        :return:
        '''
        self.driver.find_element_by_xpath('/html/body/div/div[2]/span[1]/a[2]').click()
        iframe_ma = self.driver.find_elements_by_xpath('/html/body/div[3]/div/iframe')
        self.driver.switch_to.frame(iframe_ma[0])
        self.driver.implicitly_wait(30)
        sleep(2)
        self.driver.find_element_by_id('userName').send_keys(name)
        if sex == 0:
            self.driver.find_element_by_xpath('//*[@id="userSex" and @value="0"]').click()
        elif sex == 1:
            self.driver.find_element_by_xpath('//*[@id="userSex" and @value="1"]').click()
        self.driver.find_element_by_id('user-tel').send_keys(tel)
        self.driver.find_element_by_id('user-email').send_keys(email)
        self.driver.find_element_by_id('userAccount').send_keys(account)
        self.driver.find_element_by_id('loginPwd').send_keys(pwd)
        self.driver.find_element_by_id('confirmPwd').send_keys(pwd)
        sleep(2)
        self.driver.find_element_by_id('submitBtn').click()
        sleep(2)

    def change_password(self,userinfo,newpwd):
        '''
        修改密码
        :param account: 需要修改的用户的账户
        :param newpwd:新密码
        :return:
        '''
        iframe_ma = self.driver.find_elements_by_xpath('/html/body/div/section/div[2]/div[2]/iframe')
        self.driver.switch_to.frame(iframe_ma[0])
        self.driver.find_element_by_id("searchValue").send_keys(userinfo)
        self.driver.find_element_by_id("searchBtn").click()
        self.driver.implicitly_wait(30)
        sleep(2)
        self.driver.find_element_by_class_name("icon-key").click()
        iframe_ma = self.driver.find_elements_by_xpath('/html/body/div[3]/div/iframe')
        self.driver.switch_to.frame(iframe_ma[0])
        self.driver.find_element_by_xpath('/html/body/div/form/table/tbody/tr[1]/td/input[2]').send_keys(newpwd)
        self.driver.find_element_by_xpath('/html/body/div/form/table/tbody/tr[2]/td/input').send_keys(newpwd)
        sleep(2)
        self.driver.find_element_by_xpath('/html/body/div/form/table/tbody/tr[3]/td/button').click()

    def change_userinfo(self,userinfo,change):
        '''
        修改用户信息
        :param userinfo:
        :param change: 修改信息字典
        :return:
        '''
        iframe_ma = self.driver.find_elements_by_xpath('/html/body/div/section/div[2]/div[2]/iframe')
        self.driver.switch_to.frame(iframe_ma[0])
        self.driver.find_element_by_id("searchValue").send_keys(userinfo)
        self.driver.find_element_by_id("searchBtn").click()
        self.driver.implicitly_wait(30)
        sleep(2)
        self.driver.find_element_by_class_name("ml-5").click()
        iframe_ma = self.driver.find_elements_by_xpath('/html/body/div[3]/div/iframe')
        self.driver.switch_to.frame(iframe_ma[0])
        for k,v in change.items():
            if k == 'tel':
                self.driver.find_element_by_id('user-tel').clear()
                self.driver.find_element_by_id('user-tel').send_keys(v)
                self.driver.find_element_by_xpath('/html/body/div/div/form/table/tbody/tr[8]/td/button').click()
                sleep(2)
                self.driver.find_element_by_xpath('/html/body/div/div/form/table/tbody/tr[8]/td/button').click()
                sleep(2)

    def delet_user(self,userinfo):
        '''
        删除用户
        :param userinfo: 需要删除的用户的名称或者电话或者邮箱
        :return:
        '''
        iframe_ma = self.driver.find_elements_by_xpath('/html/body/div/section/div[2]/div[2]/iframe')
        self.driver.switch_to.frame(iframe_ma[0])
        self.driver.find_element_by_id("searchValue").send_keys(userinfo)
        sleep(2)
        self.driver.find_element_by_id("searchBtn").click()
        sleep(2)
        self.driver.find_element_by_xpath('/html/body/div/table/tbody/tr/td[9]/a[4]').click()
        sleep(2)
        self.driver.find_element_by_xpath('/html/body/div[3]/div[1]/span[2]/a[1]').click()
        sleep(2)
        self.driver.back()

if __name__ == '__main__':
    c = Cms()
    c.login()
    c.into_default_usermanager_window()
    c.select_user("test1126@qq.com")

    c.add_user("zrq",0,"15700013234","2842250186@qq.com","zrq","123456")

    c.into_default_usermanager_window()
    c.change_password("2842250186@qq.com","654321")

    c.into_default_usermanager_window()
    c.change_userinfo("2842250186@qq.com",{'tel':'15700010000'})
    c.into_default_usermanager_window()
    c.delet_user("2842250186@qq.com")











