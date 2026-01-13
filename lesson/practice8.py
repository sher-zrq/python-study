# coding=utf-8
"""
Author:瑞琪
Time:2025/12/30 16:30
"""
from selenium import webdriver
from time import *

import unittest
from selenium import webdriver
from time import *
from lesson.HTMLTestRunnerNew import HTMLTestRunner

class TestCms(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.driver = webdriver.Chrome()
        cls.driver.get("http://49.233.201.254:8080/cms/manage/login.do")
        cls.driver.maximize_window()
        sleep(2)

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()

    def test_01_login(self):
        self.driver.find_element_by_id('userAccount').send_keys("admin")
        self.driver.find_element_by_id('loginPwd').send_keys("123456")
        self.driver.implicitly_wait(30)
        sleep(2)
        self.driver.find_element_by_id("loginBtn").click()
        self.driver.implicitly_wait(30)
        sleep(2)

    def test_02_select(self):
        self.driver.switch_to.default_content()
        self.driver.find_element_by_id('menu-user').click()
        self.driver.find_element_by_xpath('/html/body/div/aside/div/dl[1]/dd/ul/li[1]').click()
        self.driver.implicitly_wait(30)
        sleep(2)
        iframe_ma = self.driver.find_elements_by_xpath('/html/body/div/section/div[2]/div[2]/iframe')
        self.driver.switch_to.frame(iframe_ma[0])
        self.driver.implicitly_wait(30)
        sleep(2)
        self.driver.find_element_by_id('searchValue').send_keys("test1126@qq.com")
        self.driver.implicitly_wait(30)
        sleep(2)
        self.driver.find_element_by_id("searchBtn").click()
        self.driver.implicitly_wait(30)
        sleep(2)

    def test_03_adduser(self):
        self.driver.find_element_by_xpath('/html/body/nav/a').click()
        sleep(2)
        self.driver.find_element_by_xpath('/html/body/div/div[2]/span[1]/a[2]').click()
        iframe_ma = self.driver.find_elements_by_xpath('/html/body/div[3]/div/iframe')
        self.driver.switch_to.frame(iframe_ma[0])
        self.driver.implicitly_wait(30)
        sleep(2)
        self.driver.find_element_by_id('userName').send_keys('zrq')
        self.driver.find_element_by_xpath('//*[@id="userSex" and @value="0"]').click()
        self.driver.find_element_by_id('user-tel').send_keys('15700013032')
        self.driver.find_element_by_id('user-email').send_keys('2842250186@qq.com')
        self.driver.find_element_by_id('userAccount').send_keys('zrq')
        self.driver.find_element_by_id('loginPwd').send_keys('123456')
        self.driver.find_element_by_id('confirmPwd').send_keys('123456')
        sleep(2)
        self.driver.find_element_by_id('submitBtn').click()
        sleep(2)

    def test_04_change_password(self):
        self.driver.switch_to.default_content()
        self.driver.find_element_by_id('menu-user').click()
        self.driver.find_element_by_xpath('/html/body/div/aside/div/dl[1]/dd/ul/li[1]').click()
        self.driver.implicitly_wait(30)
        sleep(2)
        iframe_ma = self.driver.find_elements_by_xpath('/html/body/div/section/div[2]/div[2]/iframe')
        self.driver.switch_to.frame(iframe_ma[0])
        self.driver.find_element_by_id("searchValue").send_keys('2842250186@qq.com')
        self.driver.find_element_by_id("searchBtn").click()
        self.driver.implicitly_wait(30)
        sleep(2)

        self.driver.find_element_by_class_name("icon-key").click()
        iframe_ma = self.driver.find_elements_by_xpath('/html/body/div[3]/div/iframe')
        self.driver.switch_to.frame(iframe_ma[0])

        self.driver.find_element_by_xpath('/html/body/div/form/table/tbody/tr[1]/td/input[2]').send_keys('654321')
        self.driver.find_element_by_xpath('/html/body/div/form/table/tbody/tr[2]/td/input').send_keys('654321')
        sleep(2)
        self.driver.find_element_by_xpath('/html/body/div/form/table/tbody/tr[3]/td/button').click()
        sleep(2)

    def test_05_change_userinfo(self):
        self.driver.switch_to.default_content()
        self.driver.find_element_by_id('menu-user').click()
        self.driver.find_element_by_xpath('/html/body/div/aside/div/dl[1]/dd/ul/li[1]').click()
        self.driver.implicitly_wait(30)
        sleep(2)
        iframe_ma = self.driver.find_elements_by_xpath('/html/body/div/section/div[2]/div[2]/iframe')
        self.driver.switch_to.frame(iframe_ma[0])
        self.driver.find_element_by_id("searchValue").send_keys('2842250186@qq.com')
        self.driver.find_element_by_id("searchBtn").click()
        self.driver.implicitly_wait(30)

        sleep(2)
        self.driver.find_element_by_class_name("ml-5").click()
        iframe_ma = self.driver.find_elements_by_xpath('/html/body/div[3]/div/iframe')
        self.driver.switch_to.frame(iframe_ma[0])

        self.driver.find_element_by_id('user-tel').clear()
        self.driver.find_element_by_id('user-tel').send_keys('15700010000')
        self.driver.find_element_by_xpath('/html/body/div/div/form/table/tbody/tr[8]/td/button').click()
        sleep(2)
        self.driver.find_element_by_xpath('/html/body/div/div/form/table/tbody/tr[8]/td/button').click()
        sleep(2)

    def test_06_delete(self):
        self.driver.switch_to.default_content()
        self.driver.find_element_by_id('menu-user').click()
        self.driver.find_element_by_xpath('/html/body/div/aside/div/dl[1]/dd/ul/li[1]').click()
        self.driver.implicitly_wait(30)
        sleep(2)
        iframe_ma = self.driver.find_elements_by_xpath('/html/body/div/section/div[2]/div[2]/iframe')
        self.driver.switch_to.frame(iframe_ma[0])
        self.driver.find_element_by_id("searchValue").send_keys('2842250186@qq.com')
        sleep(2)
        self.driver.find_element_by_id("searchBtn").click()
        sleep(2)

        self.driver.find_element_by_xpath('/html/body/div/table/tbody/tr/td[9]/a[4]').click()
        sleep(2)
        self.driver.find_element_by_xpath('/html/body/div[3]/div[1]/span[2]/a[1]').click()
        sleep(2)
        self.driver.back()
        sleep(2)

if __name__ == '__main__':
    filename = r'/Users/zhouruiqi/Desktop/pythonStudy/lesson/ui_report_cms.html'

    # 第二步：定义一个用例的目录
    start_dir = r'/Users/zhouruiqi/Desktop/pythonStudy/lesson/'

    # 第三步：创建一个写入报告的文件对象
    f = open(filename, 'wb')  # wb是以二进制的方式

    # 第四步：调用discover方法搜素指定目录下的模块中所有以test开头的测试用例，并生成一个套件对象
    # discover方法会拾取指定目录下的lesson10.py模块中搜索以test开头的用例，并保存在discover套间对象中
    discover = unittest.defaultTestLoader.discover(start_dir, pattern='practice8.py')
    runner = HTMLTestRunner(stream=f,
                            title="Cms_ui自动化测试报告",
                            description='用例执行情况如下',
                            tester='瑞琪'
                            )
    runner.run(discover)


