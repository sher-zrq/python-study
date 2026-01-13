# coding=utf-8
"""
Author:瑞琪
Time:2025/12/29 14:48
"""

#1.cmsUI自动化测试用例
from selenium import webdriver#通过selenium导入webdriver包
from time import *


driver = webdriver.Chrome()#通过webdriver包中的Chrome()类实例化一个浏览器对象driver出来
driver.get("http://49.233.201.254:8080/cms/manage/login.do")#通过driver对象调用get方法打开百度
sleep(2)#休眠2秒
driver.maximize_window()#通过浏览器对象driver调用maximize_window()最大化窗口
#a.cms登录
driver.find_element_by_id("userAccount").send_keys("admin")#账户输入框输入admin
driver.find_element_by_id("loginPwd").send_keys("123456")#密码输入框输入123456
sleep(2)
driver.find_element_by_id("loginBtn").click()#点击登录按钮

#b.搜索用户
driver.implicitly_wait(30)#隐式等待30秒
driver.find_element_by_id('menu-user').click()#点击用户中心
sleep(1)
driver.implicitly_wait(30)#隐式等待30秒
driver.find_element_by_xpath('/html/body/div/aside/div/dl[1]/dd/ul/li[1]').click()#点击用户管理
sleep(1)
driver.implicitly_wait(30)#隐式等待30秒
iframe_tr = driver.find_elements_by_xpath('/html/body/div/section/div[2]/div[2]/iframe')#找到frame框
driver.switch_to.frame(iframe_tr[0])#切换搜索用户所在的frame框
driver.find_element_by_id("searchValue").send_keys("test1126@qq.com")#输入框输入zrq@qq.com
sleep(1)
driver.implicitly_wait(30)#隐式等待30秒
driver.find_element_by_id("searchBtn").click()#点击搜索按钮
sleep(3)
driver.implicitly_wait(30)#隐式等待30秒
driver.find_element_by_xpath('/html/body/nav/a').click()#点击刷新

#c.添加用户
sleep(3)
driver.implicitly_wait(30)#隐式等待30秒
driver.find_element_by_xpath('/html/body/div/div[2]/span[1]/a[2]').click()#点击添加用户
# driver.switch_to.default_content()
iframe_main = driver.find_elements_by_xpath('/html/body/div[3]/div/iframe')#查找注册框所在的iframe
driver.switch_to.frame(iframe_main[0])#切换iframe
driver.implicitly_wait(10)#隐式等待30秒

driver.find_element_by_id('userName').send_keys("zrq")#输入用户姓名
driver.find_element_by_xpath('//*[@id="userSex" and @value="0"]').click()#性别选择女
driver.find_element_by_id('user-tel').send_keys("15700013234")#输入手机号
driver.find_element_by_id('user-email').send_keys("2842250186@qq.com")#输入邮箱
driver.find_element_by_id('userAccount').send_keys("zrq")#输入登录账户
driver.find_element_by_id('loginPwd').send_keys("123456")#输入登录密码
driver.find_element_by_id('confirmPwd').send_keys("123456")#输入确认密码
sleep(2)
driver.find_element_by_id('submitBtn').click()#点击确定按钮
driver.implicitly_wait(10)#隐式等待30秒

#d.修改用户密码
driver.switch_to.default_content()#返回默认窗口
driver.find_element_by_id('menu-user').click()#点击用户中心
driver.find_element_by_xpath('/html/body/div/aside/div/dl[1]/dd/ul/li[1]').click()#点击用户管理

driver.switch_to.frame(iframe_tr[0])#切换搜索用户所在的frame框
driver.implicitly_wait(30)#隐式等待30秒
sleep(2)
driver.find_element_by_id("searchValue").send_keys("2842250186@qq.com")#搜索框输入2842250186@qq.com
driver.find_element_by_id("searchBtn").click()#点击搜用户按钮
sleep(2)
driver.find_element_by_class_name("icon-key").click()#点击修改密码按钮
sleep(3)
iframe_ma = driver.find_elements_by_xpath('/html/body/div[3]/div/iframe')#查找所在的iframe
driver.switch_to.frame(iframe_ma[0])#切换iframe
sleep(2)
driver.find_element_by_xpath('/html/body/div/form/table/tbody/tr[1]/td/input[2]').send_keys("654321")#输入新密码
driver.find_element_by_xpath('/html/body/div/form/table/tbody/tr[2]/td/input').send_keys("654321")#输入确认密码
sleep(2)
driver.find_element_by_xpath('/html/body/div/form/table/tbody/tr[3]/td/button').click()#点击确认按钮
print("用户密码修改完成")
#e.重新编辑用户信息
driver.switch_to.default_content()#返回默认窗口
driver.find_element_by_id('menu-user').click()#点击用户中心
driver.find_element_by_xpath('/html/body/div/aside/div/dl[1]/dd/ul/li[1]').click()#点击用户管理
driver.switch_to.frame(iframe_tr[0])#切换搜索用户所在的frame框
driver.implicitly_wait(30)#隐式等待30秒
sleep(2)
driver.find_element_by_id("searchValue").send_keys("2842250186@qq.com")#搜索框输入2842250186@qq.com
driver.find_element_by_id("searchBtn").click()#点击搜用户按钮
sleep(2)
driver.find_element_by_class_name("ml-5").click()#点击修改信息按钮
sleep(3)
iframe_ma = driver.find_elements_by_xpath('/html/body/div[3]/div/iframe')#查找所在的iframe
driver.switch_to.frame(iframe_ma[0])#切换iframe
driver.find_element_by_id('user-tel').clear()#清空手机号所在输入框内容
sleep(2)
driver.find_element_by_id('user-tel').send_keys("15700010000")#输入新手机号
sleep(2)
driver.implicitly_wait(30)
print('点击确认')
driver.find_element_by_xpath('/html/body/div/div/form/table/tbody/tr[8]/td/button').click()#点击确认按钮
sleep(2)
driver.find_element_by_xpath('/html/body/div/div/form/table/tbody/tr[8]/td/button').click()#点击确认按钮
print('用户信息修改完成')
#f.删除用户
driver.switch_to.default_content()#返回默认窗口
driver.find_element_by_id('menu-user').click()#点击用户中心
driver.find_element_by_xpath('/html/body/div/aside/div/dl[1]/dd/ul/li[1]').click()#点击用户管理
driver.switch_to.frame(iframe_tr[0])#切换搜索用户所在的frame框
driver.implicitly_wait(30)#隐式等待30秒
sleep(2)
driver.find_element_by_id("searchValue").send_keys("2842250186@qq.com")#搜索框输入2842250186@qq.com
driver.find_element_by_id("searchBtn").click()#点击搜用户按钮
sleep(2)
driver.find_element_by_xpath('/html/body/div/table/tbody/tr/td[9]/a[4]').click()#点击删除按钮
driver.find_element_by_xpath('/html/body/div[3]/div[1]/span[2]/a[1]').click()#点击确认按钮



