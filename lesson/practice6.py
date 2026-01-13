# coding=utf-8
"""
Author:瑞琪
Time:2025/12/29 18:14
"""
from selenium import webdriver#通过selenium导入webdriver包
from time import *

#2.完成平安保险投保
driver = webdriver.Chrome()#通过webdriver包中的Chrome()类实例化一个浏览器对象driver出来
driver.get("https://baoxian.pingan.com/pa18shopnst/nstShop/index.html#/yanxuan?WT.mc_id=T00-BD-XZ-20240724-206965&WT.srch=1&bd_vid=11149647287351067584")#通过driver对象调用get方法打开平安保险官网
sleep(2)#休眠2秒
driver.maximize_window()#窗口最大化

js_main = 'window.scrollBy(0,700)'
driver.execute_script(js_main)#页面向下滑动

driver.find_element_by_xpath('/html/body/div[1]/div[2]/div/div[2]/div[2]/div[1]/div[1]/div/div[4]/a').click()#点击了解详情

sleep(2)#休眠2秒
handles = driver.window_handles
driver.switch_to.window(handles[1])#切换到新打开的页面

sleep(2)
js_mai = 'window.scrollBy(0,200)'
driver.execute_script(js_mai)#将页面向下滑动

sleep(2)
driver.find_element_by_xpath('/html/body/div[1]/div[2]/div/div[2]/div[2]/div[2]/p[2]/a').click()#点击立即投保

sleep(2)
handles = driver.window_handles
driver.switch_to.window(handles[2])#切换到新打开的页面

driver.find_element_by_class_name('remain-time').click()#关闭弹窗

js_main = 'window.scrollBy(0,700)'
driver.execute_script(js_main)#页面向下滑动

driver.find_element_by_id('applicantName').send_keys("周瑞")#投保人处姓名输入
driver.find_element_by_id('applicantCertificateNo').send_keys("510132200408200720")#身份证号输入
driver.find_element_by_id('applicantPhoneNumber').send_keys("15700001000")#手机号输入
driver.find_element_by_id('applicantEmail').send_keys("2842250188@qq.com")#邮箱输入

sleep(2)
js_mai = 'window.scrollBy(0,400)'
driver.execute_script(js_mai)#页面向下滑动

driver.find_element_by_xpath('/html/body/div/div[2]/div[1]/div[3]/div[1]/div/div/form/div/div[1]/div/div/div/label[1]/span').click()#点击被保险人为本人
sleep(2)
js_mai = 'window.scrollBy(0,400)'
driver.execute_script(js_mai)#页面向下滑动
driver.find_element_by_xpath('/html/body/div[1]/div[2]/div[1]/div[5]/div/div/form/div/div[1]/div/div/div/input').click()#点击生效日期输入框
driver.find_element_by_xpath('//td[@class ="available"]').click()#选择正确生效日期

sleep(3)

js_ma = 'window.scrollBy(0,4000)'
driver.execute_script(js_ma)#向下滑动
sleep(2)
driver.find_element_by_xpath('/html/body/div/div[2]/div[1]/div[8]/div[2]/p/label[1]/span[1]/span').click()#勾选第一个阅读条例框
driver.find_element_by_xpath('/html/body/div/div[2]/div[1]/div[8]/div[2]/p/label[2]/span[1]/span').click()#勾选第二个阅读条例框
driver.find_element_by_xpath('/html/body/div/div[2]/div[1]/div[8]/div[2]/p/label[3]/span[1]/span').click()##勾选第三个阅读条例框

driver.find_element_by_id('quoteNowBtn').click()#点击立即投保按钮
sleep(2)
driver.find_element_by_xpath('/html/body/div[1]/div[2]/div[1]/div[8]/div[4]/div/div[3]/span/button').click()#点击已阅读，去支付按钮，进行下一个条例的阅读
driver.find_element_by_xpath('/html/body/div[1]/div[2]/div[1]/div[8]/div[4]/div/div[3]/span/button').click()#点击已阅读，去支付按钮，进行下一个条例的阅读
driver.find_element_by_xpath('/html/body/div[1]/div[2]/div[1]/div[8]/div[4]/div/div[3]/span/button').click()#点击已阅读，去支付按钮，跳转到支付页面


