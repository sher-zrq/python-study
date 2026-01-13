# coding=utf-8
"""
Author:瑞琪
Time:2025/12/30 14:44
"""

#为了解决用例分离的问题，引入了unittest单元测试框架
#unittest单元测试最开始的时候是开发使用unittest单元测试框架做白盒测试，后续测试引用unittest单元测试框架来管理用例
# import unittest
# class TestCms(unittest.TestCase):#创建一个类，这个类继承了unittest单元测试框架中的TestCase类
#     @classmethod
#     def setUpClass(cls) -> None:#在所有类的用例前运行一次
#         print('类的开始')
#
#     @classmethod
#     def tearDownClass(cls) -> None:#在所有类的用例运行结束之后执行一次
#         print('类的结束')
#
#     def setUp(self) -> None:
#         print('方法的开始')
#
#     def tearDown(self) -> None:
#         print('方法的结束')
#
#     def test_01(self):#在unittest框架中用例必须以test开头
#         print(111111)
#
#     @unittest.skip#跳过此条用例
#     def test_02(self):#在unittest单元测试框架中运行用例的顺序是以ACSII码的顺序进行执行，0-9 A-Z a-z
#         print(222222)
#
#     @unittest.skipIf(3>2,"满足条件此用例跳过")#当你的用例不想执行时怎么跳过
#     def test_a(self):
#         print(3333333)
#
#     def test_b(self):
#         print(4444444)
#
#     def test_03(self):
#         print(555555)
#
#     def test_A(self):
#         print(666666)
#
#     def test_B(self):
#         print(777777)##111111
#                    #222222
#                    #555555
#                    #666666
#                    #777777
#                   #3333333
#                   #4444444
#
# if __name__ == '__main__':
#     unittest.main()#unittest单元测试框架中运行用例的第一种方式

import unittest
from selenium import webdriver
from time import *

from lesson.HTMLTestRunnerNew import HTMLTestRunner


class Baidu_Search(unittest.TestCase):
    def setUp(self) -> None:
        self.driver = webdriver.Chrome()
        self.driver.get("http://www.baidu.com")
        self.driver.maximize_window()
        sleep(3)

    def tearDown(self) -> None:
        sleep(3)
        self.driver.find_element_by_id('chat-submit-button').click()
        sleep(5)
        self.driver.quit()

    def test_01_dcs(self):
        self.driver.find_element_by_id('chat-textarea').send_keys('dcs')
        sleep(3)

    def test_02_selenium(self):
        self.driver.find_element_by_id('chat-textarea').send_keys('selenium')
        sleep(3)

    def test_03_python(self):
        self.driver.find_element_by_id('chat-textarea').send_keys('python')
        sleep(3)

if __name__ == '__main__':
    #第一种运行unittest单元测试框架中用例的方法：通过main运行
    #unittest.main()

    # # 第二种运行unittest单元测试框架中用例的方法01
    # suite1 = unittest.TestSuite()
    # suite1.addTest(Baidu_Search('test_02_selenium'))
    # runner = unittest.TextTestRunner()
    # runner.run(suite1)
    #
    # #第二种运行unittest单元测试框架中用例的方法02
    # suite = unittest.TestSuite()#通过unittest中的TestSuite()类实例化一个suite对象
    # suite.addTest((Baidu_Search('test_01_dcs'),Baidu_Search('test_02_selenium'),Baidu_Search('test_03_python')))
    # runner = unittest.TextTestRunner()
    # runner.run(suite)

    #第三种运行unittest单元测试框架中的用例：
    #第一步：定义一个生成报告的文件名和对应的文件路径
    filename = r'/Users/zhouruiqi/Desktop/pythonStudy/lesson/ui_report.html'

    #第二步：定义一个用例的目录
    start_dir = r'/Users/zhouruiqi/Desktop/pythonStudy/lesson/'

    #第三步：创建一个写入报告的文件对象
    f = open(filename,'wb')#wb是以二进制的方式

    #第四步：调用discover方法搜素指定目录下的模块中所有以test开头的测试用例，并生成一个套件对象
    #discover方法会拾取指定目录下的lesson10.py模块中搜索以test开头的用例，并保存在discover套间对象中
    discover = unittest.defaultTestLoader.discover(start_dir,pattern='lesson10.py')
    runner = HTMLTestRunner(stream=f,
                            title="百度ui自动化测试报告",
                            description = '用例执行情况如下',
                            tester = 'ruiqi'
                            )
    runner.run(discover)












