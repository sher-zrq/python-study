# coding=utf-8
"""
Author:瑞琪
Time:2025/12/25 18:09
"""

#ui自动化
#用手工操作用户ui界面的方式，用代码去实现自动化操作的验证的行为
#2.优点
#a.解决重复性的功能测试的验证(回归测试)
#b.减少测试人员回归测试时用例侧漏和验证点漏侧
#c.减少回归测试人力，时间成本，提高测试效率

#3.什么样的项目适合做自动化
#a.需求比较稳定，需求变更不能太频繁
#b.项目周期长
#c.ui控件和页面元素不能频繁变更

#4.UI自动化测试的场景
#用来做回归测试

#5.ui自动化覆盖率
#a.用例数量的覆盖率：占当前迭代版本功能的测试用例的15%-20%
#b.场景的覆盖率：占当前迭代版本功能场景的70%-80%

#6.UI自动化的用例在那个阶段执行
#代替手工回归测试

#7.有哪些场景不能覆盖
#动态验证码
#找回密码
#人脸识别
#发送短信的业务场景
#NoSuchElementException:没有该元素异常
#ElementNotSelectableExecption:元素不能选择异常
#ElementNotVisibleExecption：元素不可见异常
#NoSuchAttributeException：没有这样的属性异常
#NoSuchFrameExecption：没有frame异常
#TimeoutExecption：超时异常
#Element not visible at this pont：当前元素不可见

# from time import *
#
# from selenium import webdriver#通过selenium导入webdriver包
# from selenium.webdriver.common.keys import Keys
#
# driver = webdriver.Chrome()#通过webdriver包中的Chrome()类实例化一个浏览器对象driver出来
# driver.get("https://cn.bing.com/")#通过driver对象调用get方法打开百度
# sleep(2)#休眠4秒
# driver.maximize_window()#通过浏览器对象driver调用maximize_window()最大化窗口
# # sleep(2)
# driver.minimize_window()#通过浏览器对象driver调用minimize_window()最小化窗口
#1.id定位：通过标签的id属性定位到该标签(定位输入框)
#定位到对应ID为sb_form_q的标签，再调用send_keys方法进行内容的输入
# driver.find_element_by_id("sb_form_q").send_keys("python")

#2.class定位：通过标签class属性定位该标签
#当标签的属性值没有连续时，不可使用这个元素定位的方式
# driver.find_element_by_class_name("sb_form_q").send_keys("python")

#3.link_text()定位：精准定位，通过链接标签的文本信息进行定位
# driver.find_element_by_link_text("登录").click()

#4.partial_link_text()定位：模糊定位，通过链接标签的部分文本信息进行定位
#driver.find_element_by_partial_link_text("登").click()

#5.xpath定位：根据标签的xpath路径进行定位
#xpath相对路径://*[@id="chat-textarea"]
#解释：//表示在某个层级下*代表任意标签@代表的是某个属性
#在某个层级下，任意的一个标签的id属性值为chat-textarea
#driver.find_element_by_xpath('//*[@id="sb_form_q"]').send_keys("dcs1")
#driver.find_element_by_xpath('//*[@id="sb_form_q"]').send_keys("dcs1")

#绝对路径
#div[1]div[3]在这个div[1]标签下面用了div标签，会在div[1]标签下面找到所有的div标签
#从上往下用找到的div标签，在第三个所以是div[3]

#JavaScript定位：js定位通过编写js脚本进行定位
# js = 'document.getElementById("sb_form_q").value="dcs1"'
# driver.execute_script(js)

#7.tag_name定位：根据标签名进行定位
#element默认定位到第一个XXx标签，只适合定位当前页面只有一个XXX标签的时候
#


#elements:会将所有的textarea标签对象保存咋一个列表中
# list1 = driver.find_elements_by_tag_name("input")
# for i in list1:
#     if i.get_attribute("id") == "sb_form_q":
#         i.send_keys("dcs1")
#
# from time import *
# from selenium import webdriver#通过selenium导入webdriver包
# driver = webdriver.Chrome()#通过webdriver包中的Chrome()类实例化一个浏览器对象driver出来
# driver.get("http://49.233.201.254:8080/cms/manage/login.do")#通过driver对象调用get方法打开百度
# sleep(2)#休眠4秒
# driver.maximize_window()#通过浏览器对象driver调用maximize_window()最大化窗口
# driver.find_element_by_id("userAccount").send_keys("admin")
# driver.find_element_by_id("loginPwd").send_keys("123456")
# driver.find_element_by_id("loginBtn").click()

#8.name定位：根据标签的name属性值进行定位
#driver.find_element_by_name("userAccount").send_keys("")

#9.css定位：根据标签的css选择器进行定位
# driver.find_element_by_css_selector("#userAccount").send_keys("")
# driver.find_element_by_css_selector('[id=userAccount]').send_keys("")
# driver.find_element_by_css_selector('[name=userAccount]').send_keys("")
# driver.find_element_by_css_selector('div>input').send_keys("admin")

#python+selenium实现ui自动元素定位总结
#1.当有id时优先使用ID定位driver.find_element_by_id
#2.没有id时考虑name定位和class定位driver.find_element_by_name，，，driver.find_element_by_class_name
#3.没有id，name，class定位时，再考虑使用xpath定位和css定位
#4.如果是链接标签则可以考虑使用link_text定位和partail_link_text定位
#5.tag_name和JavaScript定位使用的较少，根据实际情况，具体原因进行分析
#6.当标签对应的属性下面有空格或者下划线（标签属性的值没有连续时），无法进行定位。

# #1.通过send_key方法去上传文件
# from time import *
# from selenium import webdriver#通过selenium导入webdriver包
# from selenium.webdriver import ActionChains
#
# driver = webdriver.Chrome()#通过webdriver包中的Chrome()类实例化一个浏览器对象driver出来
# driver.get("file:////Users/zhouruiqi/Desktop/html/upload_file.html")#通过driver对象调用get方法打开百度
# sleep(2)#休眠2秒
# driver.implicitly_wait(5)#隐式等待5秒，如果5秒内没有加载出来则所有元素报错
# driver.maximize_window()#通过浏览器对象driver调用maximize_window()最大化窗口
# element = driver.find_element_by_id("file")
# element.send_keys(r"/Users/zhouruiqi/Desktop/html/服务协议13.docx")


#2.定位百度隐藏框
# from time import *
# from selenium import webdriver#通过selenium导入webdriver包
# from selenium.webdriver import ActionChains
# from selenium.webdriver.support.wait import WebDriverWait
#
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support import expected_conditions as EC
#
# driver = webdriver.Chrome()#通过webdriver包中的Chrome()类实例化一个浏览器对象driver出来
# driver.get("https://www.baidu.com/")#通过driver对象调用get方法打开百度
# sleep(2)#休眠2秒
# driver.implicitly_wait(5)#隐式等待5秒，如果5秒内没有加载出来则所有元素报错
#
# driver.maximize_window()#通过浏览器对象driver调用maximize_window()最大化窗口
#1.直接点击
# driver.find_element_by_id("s-usersetting-top").click()
# driver.find_element_by_link_text("搜索设置").click()
#2.鼠标悬停
# mouse = driver.find_element_by_id("s-usersetting-top")
# ActionChains(driver).move_to_element(mouse).click().perform()
# driver.find_element_by_link_text("首页设置").click()

#3.模拟双击
# elem = driver.find_element_by_class_name("hot-refresh-text")
# actions = ActionChains(driver)
# actions.double_click(elem).perform()

#4.selenium中的等待
#1.线程等待 ==》 sleep（5） 不管页面元素有没有加载出来都会强制等待5秒
#2.隐式等待==》implicitly_wait（5）又称为智能等待，等待页面元素加载5秒，如果在5秒内页面元素全部加载出来则马上向下继续执行代码，如果超过5秒没有加载出来则报错
#3.显示等待 ==》webdriverwait（5）等待页面的指定的元素加载5秒，如果5秒内某个指定元素加载出来以后，则马上向下执行代码，如果超过5秒则报错
# from time import *
# from selenium import webdriver#通过selenium导入webdriver包
# from selenium.webdriver.support.wait import WebDriverWait
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support import expected_conditions as EC
#
# driver = webdriver.Chrome()#通过webdriver包中的Chrome()类实例化一个浏览器对象driver出来
# driver.get("https://www.baidu.com/")#通过driver对象调用get方法打开百度
# sleep(2)#休眠2秒
# driver.implicitly_wait(5)#隐式等待5秒，如果5秒内没有加载出来则所有元素报错
# driver.maximize_window()#通过浏览器对象driver调用maximize_window()最大化窗口
# # 显示等待解释：让浏览器对象等待5秒，每0.5秒刷新一次浏览器矿象，知道页面元素中有id属性的值
# #为chat-textarea元素出来的时候，则继续向下指定代码，如果没有加载出来则报错
# WebDriverWait(driver,5,poll_frequency=0.5).until(EC.presence_of_all_elements_located((By.ID,"chat-textarea")))
# driver.find_element_by_id("chat-textarea").send_keys("dcs71")

#获取浏览器的title信息
# from time import *
# from selenium import webdriver#通过selenium导入webdriver包
# driver = webdriver.Chrome()#通过webdriver包中的Chrome()类实例化一个浏览器对象driver出来
# driver.get("https://www.baidu.com/")#通过driver对象调用get方法打开百度
# sleep(3)#休眠2秒
# title = driver.title#获取浏览器当前窗口title信息
# print(title)

#6.打开一个新的窗口
# from time import *
# from selenium import webdriver#通过selenium导入webdriver包
# driver = webdriver.Chrome()#通过webdriver包中的Chrome()类实例化一个浏览器对象driver出来
# driver.get("https://www.baidu.com/")#通过driver对象调用get方法打开百度
# sleep(3)#休眠2秒
# win1 = 'window.open("https://www.taobao.com/")'
# driver.execute_script(win1)

#7.获取窗口的大小
# from time import *
# from selenium import webdriver#通过selenium导入webdriver包
# driver = webdriver.Chrome()#通过webdriver包中的Chrome()类实例化一个浏览器对象driver出来
# driver.get("https://www.baidu.com/")#通过driver对象调用get方法打开百度
# sleep(3)#休眠2秒
# size = driver.get_window_size()
# print(size)
# sleep(3)
# driver.maximize_window()
# size2 = driver.get_window_size()
# print(size2)

#8.关闭窗口
# from time import *
# from selenium import webdriver#通过selenium导入webdriver包
# driver = webdriver.Chrome()#通过webdriver包中的Chrome()类实例化一个浏览器对象driver出来
# driver.get("https://www.baidu.com/")#通过driver对象调用get方法打开百度
# sleep(3)#休眠2秒
# win1 = 'window.open("https://www.taobao.com/")'
# driver.execute_script(win1)
# driver.quit()

#9.窗口的切换
#获取当前窗口的句柄
#切换窗口句柄的第一种方式：根据句柄的索引位进行切换，只适用于只有两个窗口的时候
# from time import *
# from selenium import webdriver#通过selenium导入webdriver包
# driver = webdriver.Chrome()#通过webdriver包中的Chrome()类实例化一个浏览器对象driver出来
# driver.get("https://www.baidu.com/")#通过driver对象调用get方法打开百度
# sleep(3)#休眠2秒
# win1 = 'window.open("https://www.taobao.com/")'
# driver.execute_script(win1)
# driver.implicitly_wait(30)
# sleep(3)
# title1 = driver.title
# print(title1)
#
# handle1 = driver.window_handles
# print(handle1)
# driver.switch_to.window(handle1[1])
# print(driver.title)

#切换窗口句柄的第二种方式：通过for循环进行切换
# from time import *
# from selenium import webdriver#通过selenium导入webdriver包
# driver = webdriver.Chrome()#通过webdriver包中的Chrome()类实例化一个浏览器对象driver出来
# driver.get("https://www.baidu.com/")#通过driver对象调用get方法打开百度
# sleep(3)#休眠2秒
# win1 = 'window.open("https://www.taobao.com/")'
# driver.execute_script(win1)
# driver.implicitly_wait(30)
# win2 = 'window.open("https://www.jd.com/")'
# sleep(3)
# title1 = driver.title
# print(title1)
#
# handle1 = driver.window_handles
# for i in handle1:
#     driver.switch_to.window(i)
#     sleep(3)
#     if driver.title == "淘宝":
#         break
# title2 = driver.title
# print(title2)

#切换iframe框
# from time import *
# from selenium import webdriver#通过selenium导入webdriver包
# driver = webdriver.Chrome()#通过webdriver包中的Chrome()类实例化一个浏览器对象driver出来
# driver.get("https://mail.163.com")#通过driver对象调用get方法打开百度
# driver.maximize_window()
# sleep(3)
# #定位iframe框的第一种方式：通过定位ifra框的xpath路径
# iframe1 = driver.find_elements_by_xpath('/html/body/div[3]/div[3]/div[1]/div/div[3]/div[1]/div[2]/iframe')
# driver.switch_to.frame(iframe1)
#
# #定位iframe框的第二种方式，根据标签名称进行定位
# iframe1 = driver.find_elements_by_tag_name("iframe")
# driver.switch_to.frame(iframe1)
#
# #定位iframe框的第三种方式
# driver.switch_to.frame(0)

#12.获取标签元素的文本信息

# from selenium import webdriver#通过selenium导入webdriver包
# from selenium.webdriver.common.keys import Keys
# from time import *
#
# driver = webdriver.Chrome()#通过webdriver包中的Chrome()类实例化一个浏览器对象driver出来
# driver.get("https://cn.bing.com/")#通过driver对象调用get方法打开百度
# sleep(2)#休眠4秒
# driver.maximize_window()#通过浏览器对象driver调用maximize_window()最大化窗口
# # sleep(2)
#
# #13.刷新窗口
# from selenium import webdriver#通过selenium导入webdriver包
# from selenium.webdriver.common.keys import Keys
# from time import *
# driver = webdriver.Chrome()#通过webdriver包中的Chrome()类实例化一个浏览器对象driver出来
# driver.get("https://cn.bing.com/")#通过driver对象调用get方法打开百度
# sleep(2)#休眠4秒
# driver.maximize_window()#通过浏览器对象driver调用maximize_window()最大化窗口
# # sleep(2)
# driver.find_element_by_id("chat-textarea").send_keys("dcs71")
# sleep(2)
# driver.refresh()

#14.返回上一步
# from selenium import webdriver#通过selenium导入webdriver包
# from selenium.webdriver.common.keys import Keys
# from time import *
# driver = webdriver.Chrome()#通过webdriver包中的Chrome()类实例化一个浏览器对象driver出来
# driver.get("https://cn.bing.com/")#通过driver对象调用get方法打开百度
# sleep(2)#休眠4秒
# driver.maximize_window()#通过浏览器对象driver调用maximize_window()最大化窗口
# # sleep(2)
# driver.find_element_by_id("chat-textarea").send_keys("dcs71")
# sleep(2)
# driver.back()

#15.下拉选择框的定位
# from selenium import webdriver#通过selenium导入webdriver包
# from selenium.webdriver.common.keys import Keys
# from time import *
# from selenium.webdriver.support.select import Select
# driver = webdriver.Chrome()#通过webdriver包中的Chrome()类实例化一个浏览器对象driver出来
# driver.get("file:")#通过driver对象调用get方法打开百度
# sleep(2)#休眠4秒
#
# #a.根据下拉选择框的索引进行定位
# s = driver.find_element_by_id("dropd2")
# Select(s).select_by_index(5)
# #b.根据下拉选择框中的option标签的value属性值进行定位
# Select(s).select_by_value('option5')
# #c.根据下拉选择框中的option标签的文本信息进行定位
# Select(s).select_by_visible_text('湖州')

#16.警告型弹窗
# from selenium import webdriver#通过selenium导入webdriver包
# from selenium.webdriver.common.keys import Keys
# from time import *
# driver = webdriver.Chrome()#通过webdriver包中的Chrome()类实例化一个浏览器对象driver出来
# driver.get("file:")#通过driver对象调用get方法打开百度
# sleep(2)#休眠4秒
# alter = driver.switch_to.alert
# alter.accept()
# alter.dismiss()

#17.输入类型的alert弹窗
# from selenium import webdriver#通过selenium导入webdriver包
# from selenium.webdriver.common.keys import Keys
# from time import *
# driver = webdriver.Chrome()#通过webdriver包中的Chrome()类实例化一个浏览器对象driver出来
# driver.get("file:")#通过driver对象调用get方法打开百度
# sleep(2)#休眠4秒
# driver.maximize_window()#通过浏览器对象driver调用maximize_window()最大化窗口
# sleep(2)
# driver.find_element_by_class_name("alert").click()
# sleep(2)
# alter = driver.switch_to.alert
# alter.send_keys("zrq")
# alter.accept()
# sleep(2)

#18.Key类，可以做出一些键盘上的快捷键
# from selenium import webdriver#通过selenium导入webdriver包
# from selenium.webdriver.common.keys import Keys
# from time import *
# driver = webdriver.Chrome()#通过webdriver包中的Chrome()类实例化一个浏览器对象driver出来
# driver.get("https://www.baidu.com/")#通过driver对象调用get方法打开百度
# sleep(2)#休眠4秒
# driver.maximize_window()#通过浏览器对象driver调用maximize_window()最大化窗口
# sleep(2)
# a = driver.find_element_by_id('chat-textarea')
# a.send_keys("selenium")
# sleep(2)
# a.send_keys(Keys.BACK_SPACE)
# sleep(1)
# a.send_keys(Keys.COMMAND,'a')
# sleep(1)
# a.send_keys(Keys.COMMAND,'x')
# sleep(1)
# a.send_keys(Keys.COMMAND,'v')
# sleep(1)
# a.send_keys(Keys.COMMAND,'a')
# sleep(1)
# a.send_keys(Keys.COMMAND,'c')
# sleep(1)
# a.click()
# sleep(1)
# a.send_keys(Keys.COMMAND,'v')
# for i in range(7):
#     a.send_keys(Keys.BACK_SPACE)
#     sleep(1)
# driver.find_element_by_id('chat-submit-button').click()


# from selenium import webdriver#通过selenium导入webdriver包
# from selenium.webdriver.common.keys import Keys
# from time import *
# driver = webdriver.Chrome()#通过webdriver包中的Chrome()类实例化一个浏览器对象driver出来
# driver.get("https://www.baidu.com/")#通过driver对象调用get方法打开百度
# sleep(2)#休眠4秒
# driver.maximize_window()
#
# def find_element(a,*value):
#     '''
#     封装一个定位元素的公共方法
#     :param a:
#     :param value:
#     :return:
#     '''
#     sleep(2)
#     return driver.find_element_by_id(a).send_keys(value)










