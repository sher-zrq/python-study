# coding=utf-8
"""
Author:瑞琪
Time:2025/12/26 09:02
"""
# from selenium import webdriver
# driver = webdriver.Chrome()
# driver.get("https://www.baidu.com")


#python中的模块
#timem模块
#1.包和目录：包和模块可以被其他模块导入使用，目录不可以被导入使用
#2.新建一个包的时候，包里面会自带一个__init__.py，这个__init__.py模块是用来初始化当前这个包下面所有的内容的
#3.有__init__.py模块才能叫包
#4.python当中分为内置模块和自定义模块

#time模块
#第一种导入模块的方法
# import time#导入time模块
# from timeit import default_number
#
# print(time.time())#查看当前的时间戳（从1970年1月1日到现在的秒数）
# print(time.ctime())#查看当前的时间
# time.sleep(3)#强制等待3秒，线程等待3秒，休眠3秒
# print(time.asctime())#转换位asc码显示当前时间
# print(time.strftime("%Y-%m-%d %H:%M:%S"))

# #2.第二种导入模块的方法
# from time import time
# from time import ctime
# from time import sleep
# from time import asctime
# from time import strftime
# print(time())
# print(ctime())
# sleep(3)#强制等待3秒，线程等待3秒，休眠3秒
# print(asctime())
# print(strftime("%Y-%m-%d %H:%M:%S"))
#
# #3.第三种导入方式
# from time import *
# print(time())
# print(ctime())
# sleep(3)
# print(asctime())
# print(strftime("%Y-%m-%d %H:%M:%S"))
#
# from time import time as t
# from time import ctime as c
# from time import sleep as s
# from time import asctime as a
# from time import strftime as f
#
# print(t())
# print(c())
# s(3)
# print(a())
# print(f("%Y-%m-%d %H:%M:%S"))

#python当中的random模块
#生成随机的浮点数，整数，字符串，随机做选择

# #1.random.random()该方法是生成0-1之间的浮点数，能取到0但是取不到1
# import random
# sec = random.random()
# print(sec)
#
# #2.random.randint(a,b)#生成指定范围内的整数，包括起始值和结束值
# import random
# sec = random.randint(1,10)
# print(sec)
#
# #3.random.randrange(0,10,2)生成指定范围内的奇数或偶数，不包括结束值
# import random
# sec = random.randrange(1,10,2)#随机生成一个1-10之间的奇数
# sec2 = random.randrange(0,10,2)#随机生成0-10之间的偶数
# print(sec)
# print(sec2)
#
# #4.random.sample()从序列中选择n个独立的元素
# import random
# list1 = ['test','china','dcs',11,22,33,44,55]
# a = random.sample(list1,5)#从list1这个序列中选择2个随机且独立的元素
# print(a)
#
# #5.random.choice()#生成随机字符
# import random
# name = 'gshfuanfifiajfiaf!@$#$#%@'
# a  = random.choice(name)#每次会随机选择一个序列中的1个独立的元素
# print(a)
#
# #6random.shuffle()#随机数列
# import random
# list1 = ['test','china','dcs',11,22,33,44,55]
# random.shuffle(list1)
# print(list1)
#
# #python中的hashlib模块（不可逆加密）
# import hashlib
# a = hashlib.md5()#通过hashlib中的md5()函数创建一个对象
# a.update('test'.encode('utf-8'))#通过md5加密对象调用update函数对编码格式为utf-8的字符串进行加密
# print(a.hexdigest())#通过md5加密对象调用hexdigest()方法生成一个16进制并且为32位的字符


#string模块
# whitespace = ' \t\n\r\v\f'
# ascii_lowercase = 'abcdefghijklmnopqrstuvwxyz'
# ascii_uppercase = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
# ascii_letters = ascii_lowercase + ascii_uppercase
# digits = '0123456789'
# hexdigits = digits + 'abcdef' + 'ABCDEF'
# octdigits = '01234567'
# punctuation = r"""!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~"""
# printable = digits + ascii_letters + punctuation + whitespace

#_用法,结合open函数多一点，_当变量名，代表这个变量不会使用
# for _ in range(10):
#     print(f"这是第{_}次循环")
#
# dict1 = {"name":"ruiqi"}
# for _,v in dict1.items():
#     print(_,v)


import hashlib
import string
import random

#使用random模块随机生成手机号码，自己定义前三位
def generate_Phonenumber(default_num = '178'):
    number = ''.join(random.choices(string.digits, k=8))
    return default_num + number

#用random模块随机生成六位验证码（英文，数字）
def generate_code():
    character = string.ascii_letters + string.digits
    code = ''.join(random.choices(character, k=6))
    return code

#通过md5算法将随机生成的验证码进行加密
def generate_hash(code):
    hash = hashlib.md5()
    hash.update(code.encode('utf-8'))
    return hash.hexdigest()

# a = generate_code()
# print(generate_Phonenumber())
# print(a)
# print(generate_hash(a))

#python当中的os模块
#1.os.getcwd():获取当前执行代码的模块所在的包
import os
print(os.getcwd())

#2.os.path,isfile():判断路径最后的内容是否为文件
print(os.path.isfile('/Users/zhouruiqi/Desktop/pythonStudy/lesson'))

#3.os.path.isdir()：判断路径最后的内容是否为目录
print(os.path.isdir('/Users/zhouruiqi/Desktop/pythonStudy/lesson'))

#4.os.path.exists()判断路径是否存在
print(os.path.exists('/Users/zhouruiqi/Desktop/pythonStudy/lesson'))

#5.os.listdir()列出目录下所有的文件目录
import os
print(os.listdir(os.getcwd()))

#6.os.path.split()将路径与文件或者目录进行路径的进行分割
import os
print(os.path.split(os.getcwd()))#('/Users/zhouruiqi/Desktop/pythonStudy', 'lesson')

#7.os.path.join()将路径与文件或者目录进行路径的进行拼接
import os
print(os.path.join('/Users/zhouruiqi/Desktop/pythonStudy', 'lesson'))#/Users/zhouruiqi/Desktop/pythonStudy/lesson

#8.创建一个目录os.makedirs()
# import os
# os.makedirs(r'/Users/zhouruiqi/Desktop/pythonStudy/lesson/aa')

#9.删除一个目录os.removedirs()
#os.removedirs(r'/Users/zhouruiqi/Desktop/pythonStudy/lesson/aa')

#10.os.remove()删除一个文件

#11.os.rename():重命名
#os.rename(r'/Users/zhouruiqi/Desktop/pythonStudy/lesson/aa',r'/Users/zhouruiqi/Desktop/pythonStudy/lesson/bb')

#12.os.path.dirname():获取当前执行代码的模块所在的目录
# import os
# print(os.path.dirname(__file__))#/Users/zhouruiqi/Desktop/pythonStudy/lesson
# print(os.path.dirname(os.path.dirname(__file__)))#/Users/zhouruiqi/Desktop/pythonStudy

#python中的正则，re模块
#1.match
#从第一个字符开始匹配，如果第一个字符不是要匹配度类型，则匹配失败并报错，注意，如果规则带了‘+’，则匹配一次或者多次
import re
#\\d表示的是数字字符，只有一个单独的预定义字符集时只匹配一次
# str1 = re.match("\\d","654321abcdefgjkl")
# print(str1.group())#通过group函数把匹配到的结果返回回来
# #\\D代表的是非数字字符
# str1 = re.match("\\D","a654321abcdefgjkl")
# print(str1.group())
# #符号*：匹配*前面的字符0次或者n次，*的0次可以代表不匹配
# str1 = re.match("\\d*","654321abcdefgjkl")
# print(str1.group())
# #符号+：匹配+前面的字符1次或者n次
# str1 = re.match("\\d+","654321abcdefgjkl")
# print(str1.group())
#
# #符号?：匹配?前面的字符1次或者n次，?的0次可以代表不匹配
# str1 = re.match("\\d?","654321abcdefgjkl")
# print(str1.group())
#
# #符号{}：
# #{}中的数字放n代表一定要匹配n次
# str1 = re.match("\\d{6}","6543210abcdefgjkl")
# print(str1.group())
#
# #{m,n}匹配时按m-n次进行匹配，{3,7},进行3-7次匹配，至少匹配三次
# str1 = re.match("\\d{3,7}","654321abcdefgjkl")
# print(str1.group())

#符号^代表以XX开头
# str1 = re.match("^6\\d","654321abcdefgjkl")
# print(str1.group())

#.代表匹配任意字符*代表匹配0次或n次，8$代表以8结尾
# str1 = re.match(".*8$","654321abcdefgjkl888")
# print(str1.group())

# str1 = re.match("^1[a-z][A-Z]","1rEjshduu123")
# print(str1.group())

# str1 = re.match("^1[3-9][0-9]{9}","148484848484")
# print(str1.group())
#
# str1 = re.match("^1[3-9][0-9]{9}","1422222222222")
# print(str1.group())
# str2  = '13jdshttps://www.baidu.com9'
# srt3 = re.match("https?://[^\\s]+",'https://www.baidu.com')
# print(srt3.group())
#符号^表示的匹配的字符以什么开头

#2.search
#从第一个字符开始查找，一找到就返回第一个字符串，找不到就往下找，找不到报错
# str1 = re.search("\\d","654321abcdefgjkl888")
# print(str1.group())
#
# str1 = re.search("\\d+","ahshd654321abcdefgjkl888")
# print(str1.group())

#3.findall
#从第一个字符开始找，找到全部相关匹配为止，找不到返回一个列表[]
# str1 = re.findall("\\d+","asda654321abcdefgjkl888")
# print(str1)
#
# str1 = re.findall("\\d*","asda654321abcdefgjkl888")
# print(str1)
#
# str1 = re.findall("error","error123error456error789")
# print(str1)
# #当碰到（）时只会匹配小括号内的内容
# str1 = re.findall("error(.+)error","error123error456error789")
# print(str1)

#贪婪匹配和非贪婪匹配
str1 = "asd python dfdfs python uio python 123 python dffef python"
a = re.findall("python",str1)#将字符串中的所有python匹配出来并保存在一个列表中
print(a)
#贪婪匹配（匹配第一次出现pyhton，到最后一次python出现的中间的所有内容）
b = re.findall("python(.+)python",str1)
print(b)
#非贪婪匹配，匹配的是相邻的两个python中间的内容
c = re.findall("python(.+?)python",str1)
print(c)

#4.complie
#编译模式生成对象，找到全部相关匹配为止，找不到返回一个列表[]
# str1 = "asd python dfdfs python uio python 123 python dffef python"
# str2 = re.compile("python")
# str3 = str2.findall(str1)
# print(str3)
#
# str5 = re.compile("error")
# str6 = str5.findall(str1)
# print(str6)



