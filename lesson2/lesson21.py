# coding=utf-8
"""
Author:瑞琪
Time:2026/1/6 11:05
"""
import re
import string

#1.组建接口请求的三种方式
#1.r = requests.post(url=url,data=data,json=json,headers=headers)
#2.r = requests.request('post',url = url,data = data,json = json,headers = headers)
#3.session = requests.session()

#第一种发送接口请求的方式r = requests.post(url=url,data=data,json=json,headers=headers)
import requests

from lesson2.practice2 import Cms_api


# #1.组建接口的url地址
# url = 'http://49.233.201.254:8080/cms/manage/loginJump.do'
#
# #2.组建接口地址的data(入参)
# data = {'userAccount': 'admin', 'loginPwd': '123456'}
#
# #3.组建接口的请求头信息
# headers = {'Content-Type': 'application/x-www-form-urlencoded'}
#
# #4.发送接口请求，获取响应信息
# response = requests.post(url, data=data, headers=headers)
# result = response.json()
# print(result)
# print(type(result))
#
# result1 = response.text
# print(result1)
# print(type(result1))
#
# cookie = response.cookies
# print(cookie)
#
# status = response.status_code
# print(status)
#
# res_headers = response.headers
# print(res_headers)

#
# #1.组建接口的url地址
# url = 'http://49.233.201.254:8080/cms/manage/loginJump.do?userAccount=admin&loginPwd=123456'
#
# #2.组建接口的请求头信息
# headers = {'Content-Type': 'application/x-www-form-urlencoded'}
#
# response1 = requests.get(url=url,headers=headers)
# result1 = response1.json()
# print(result1)

# #1.组建接口的url地址
# url = 'http://49.233.201.254:8080/cms/manage/loginJump.do'
#
# #2.组建接口地址的data(入参)
# data = {'userAccount': 'admin', 'loginPwd': '123456'}
#
# #3.组建接口的请求头信息
# headers = {'Content-Type': 'application/x-www-form-urlencoded'}
#
# #4.发送接口请求，获取响应信息
# response = requests.request(url, data=data, headers=headers)
# result = response.json()
# print(result)
# print(type(result))
#
# result1 = response.text
# print(result1)
# print(type(result1))
#
# cookie = response.cookies
# print(cookie)
#
# status = response.status_code
# print(status)
#
# res_headers = response.headers
# print(res_headers)


# #1.组建接口的url地址
# url = 'http://49.233.201.254:8080/cms/manage/loginJump.do'
#
# #2.组建接口地址的data(入参)
# data = {'userAccount': 'admin', 'loginPwd': '123456'}
#
# #3.组建接口的请求头信息
# headers = {'Content-Type': 'application/x-www-form-urlencoded'}
#
# #4.发送接口请求，获取响应信息
# response = requests.request("get",url, params=data, headers=headers)
# result = response.json()
# print(result)
# print(type(result))

# #1.组建接口的url地址
# url = 'http://49.233.201.254:8080/cms/manage/loginJump.do?userAccount=admin&loginPwd=123456'
#
# #2.组建接口的请求头信息
# headers = {'Content-Type': 'application/x-www-form-urlencoded'}
#
# #3.发送接口请求，获取响应信息
# response = requests.request("get",url, headers=headers)
# result = response.json()
# print(result)
# print(type(result))

# #组建接口请求的第三种方式s = requests.session()
# session = requests.Session()#通过Session类实例化一个session对象
# #1.组建接口的url地址
# url = 'http://49.233.201.254:8080/cms/manage/loginJump.do'
# #2.组建接口地址的data(入参)
# data = {'userAccount': 'admin', 'loginPwd': '123456'}
# #3.组建接口的请求头信息
# headers = {'Content-Type': 'application/x-www-form-urlencoded'}
# #4.发送接口请求，获取响应信息
# response = session.post(url, data=data, headers=headers)
# result = response.json()
# print(result)
#
# url1 = 'http://49.233.201.254:8080/cms/manage/queryUserList.do'
# data1 = {'startCrestartCreateDateateDate':'','endCreateDate':'','searchValue':'777','page':'1'}
# headers1 = {'Content-Type': 'application/x-www-form-urlencoded'}
# response1 = session.post(url1, data=data1, headers=headers1)
# result1 = response1.json()
# print(result1)

#关联接口
# class Provice():
#     def get_province(self):
#         url = 'http://www.webxml.com.cn/WebServices/WeatherWebService.asmx/getSupportProvince'
#         response = requests.get(url)
#         result = response.text
#         all = re.findall('<string>(.+?)</string>',result)
#         return all
#     def get_city(self,index):
#         url = 'http://www.webxml.com.cn/WebServices/WeatherWebService.asmx/getSupportCity'
#         data = {'byProvinceName':self.get_province()[index]}
#         response = requests.get(url,params=data)
#         result = response.text
#         print(result)
#
# if __name__ == '__main__':
#     prov = Provice()
#     prov.get_city(8)
#
# class YShop():
#     def get_uuid(self):
#         url = 'http://shop.duoceshi.com/apis/auth/code'
#         response = requests.get(url)
#         result = response.text
#         all = re.findall('"uuid":"(.+)",', result)
#         return all[0]
#     def login(self):
#         url = 'http://shop.duoceshi.com/apis/auth/login'
#         data = {"username":"admin",
#                 "password":"F2ue+unaAx8N8Osy4Sbkzf/AvAAZVnkutc/VCe3ol10D7fiF6TMn4tOjWEktMGtD9V4ePWh9SdwvYe3641lDJw==",
#                 "code":"8888",
#                 "uuid":self.get_uuid()}
#         headers = {'Content-Type': 'application/json'}
#         response = requests.post(url, json=data, headers=headers)
#         #response = requests.post(url, data=json.dumps(data), headers=headers)
#         result = response.json()
#         token = result['token']
#         print(token)
# if __name__ == '__main__':
#     y = YShop()
#     y.login()

# import json
# #json.load()用于读取json格式的文件，将文件中的数据格式转换为字典类型
# #json.loads()用于将json格式的字符串转换成字典
# #json.dump()用于存入json格式的文件将字典类型数据转换为json格式的字符串
# #json.dumps()将字典类型的数据转换为json格式的字符串
#
# json_string = '''
# {
#     "db_config":{
#         "server":"192.168.1.2",
#         "db_name":"mysqldb"
#     },
#     "sys_config":{
#         "lesson9":"127.0.0.1:8080"
#     }
# }
# '''
# #1.json.loads()用于将json格式的字符串转换成字典
# print(type(json_string))#<class 'str'>
# data = json.loads(json_string)
# print(type(data))#<class 'dict'>
# print(data['db_config']['server'])#192.168.1.2
# print(data['sys_config']['lesson9'])#127.0.0.1:8080
#
# #2.json.load()用于读取json格式的文件，将文件中的数据格式转换为字典类型
# with open(r"/Users/zhouruiqi/Desktop/pythonStudy/lesson2/data.json",'r')as f:
#     data = json.load(f)
# print(type(data))#<class 'dict'>
# print(data['db_config']['server'])#192.168.1.2
# print(data['sys_config']['lesson9'])#127.0.0.1:8080
#
# #3.json.dumps()将字典类型的数据转换为json格式的字符串
# dict1 = {'class':{'a':1,'b':2}}
# print(type(dict1))
# json_string = json.dumps(dict1,indent=4)#indent=4缩进四个字符
# print(type(json_string))
# print(json_string)
#
# #4.json.dump()用于存入json格式的文件将字典类型数据转换为json格式的字符串
# dict2 = {'class':{'a':1,'b':2,'c':3}}
# with open(r"/Users/zhouruiqi/Desktop/pythonStudy/lesson2/data1.json",'w') as f:
#     json_string = json.dump(dict2,f,indent=4)


#浅拷贝，适用于对象中不包含可变对象，浅拷贝只复制对象的引用，而不是复制引用对象的本身
#浅拷贝原对象和副本对象会共享可变的对象，如果修改副本对象中的可变对象，原始对象也会受影响
#浅拷贝的速度更快,因为它只复制对象的引用而不是新建对象
#深拷贝，深拷贝适用于对象中包含可变对象，会递归复制对象及其所有嵌套的对象，不仅复制对象的引用，还会创建对象
#深拷贝原对象和副本对象是独立的，修改副本对象，原对象不会受到影响
#深拷贝相对较慢，因为它需要递归复制对象和它所有的嵌套对象

# import copy
# #浅拷贝
# a = [1,2,3,[4,5]]
# b = copy.copy(a)
# b[3][0]='a'
#
# print(a)#[1, 2, 3, ['a', 5]]
# print(b)#[1, 2, 3, ['a', 5]]
# print(id(a))#4553477632
# print(id(b))#4566770304
# print(id(a[2]))#4429911048
# print(id(b[2]))#4429911048

#is和==的区别
#1.==只是判断两边的值是否相同，相同返回true，否则返回false
#2.is是判断两边的内存地址是否相同，内存相同返回true否则返回false

# if a[3] == b[3]:
#     print("相同")
# else:
#     print("不相同")
#
# if a[3] is b[3]:
#     print("相同")
# else:
#     print("不相同")
#
# #深拷贝
# a1 = [1,2,3,[4,5]]
# b1 = copy.deepcopy(a1)
# b1[3][0]='a'
#
# print(a1)#[1, 2, 3, [4, 5]]
# print(b1)#[1, 2, 3, ['a', 5]]
# print(id(a1))#4400973632
# print(id(b1))#4401062976
# print(id(a1[2]))#4444591112
# print(id(b1[2]))#4444591112
# print(id(a1[3]))#4521683584
# print(id(b1[3]))#4533560960
#
# if a1[3] == b1[3]:
#     print("相同")
# else:
#     print("不相同")
#
# if a1[3] is b1[3]:
#     print("相同")
# else:
#     print("不相同")

#闭包
#ddt装饰器和data装饰器
#发送一次接口请求，组建一次接口，发送十次需要组建十次
#把发送接口请求的工具类封装好，组建一次接口请求循环填入入参进行接口用例的执行
#装饰器作用：装饰器又叫做闭包，函数里面定义函数，外函数返回内函数，内函数里面编写装饰逻辑
#装饰器起始就是在不改变原有方法的前提下给这个函数或者方法增加新的功能
#ddt装饰器是用来装饰类的
#data装饰器是用来装饰方法的
#单组数据

# from ddt import ddt,data
# import unittest
# @ddt()
# class TestDdt(unittest.TestCase):
#     def setUp(self):
#         print("每个测试用例执行前都执行一遍")
#
#     def tearDown(self):
#         print("每个测试用例执行结束后都执行一遍")
#
#    # @data(1,'aa',['bb','cc'])#有了data装饰器以后，可以一次性向用例传入多个测试用例
#     @data((1,'aa','bb'),(2,'cc','dd'),(3,'ee','ff'))
#     def test_dcs71(self,value):
#         print(value)
#
# if __name__ == '__main__':
#     unittest.main()


#python中的装饰器，允许在不修改原始函数的代码情况下增加函数的功能
#装饰器的本质是一个函数，它接收了一个函数作为参数并返回新的函数
#1.装饰器的核心就是高阶函数，高阶函数指的是能够接收函数作为参数返回函数，装饰器利用了python中函数传递的特性
#2.装饰器的基本语法：是在函数定义之前使用@符号，后面跟着装饰器的名称
# def my_ddt(func):
#     def wrapper():
#         print("今天天气好")
#         func()
#         print("123456")
#     return wrapper
#
# @my_ddt
# def say_today():
#     print("hello")
# say_today()


# def rel(num):
#     def dec(func):
#         def wrapper(*args, **kwargs):
#             for _ in range(num):
#                 result = func(*args, **kwargs)
#             return result
#         return wrapper
#     return dec
#
# @rel(num=10)
# def getee(name):
#     print(f"hello{name}")
# getee('小周')

def my_zsq(func):
    def wrapper(*args,**kwargs):
        print("今天真不错")
        result = func(*args,**kwargs)
        print("今天真不错呀")
        return result
    return wrapper

@my_zsq
def geteer(name):
    print(f"helo{name}")
geteer('小周')


