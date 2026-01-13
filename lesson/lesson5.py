# coding=utf-8
"""
Author:瑞琪
Time:2025/12/24 11:05
"""
import lesson.lesson4
import lesson.test

#导入模块是会执行被导入文件中的代码
lesson.lesson4.func1()

list1 = [7,9,3,5,2,4]
a = lesson.test.twoSum(list1,8)
print(a)


#默认参数
#变量前面加*叫做可变长元组，可以传入多个函数，不确定实际入参的个数可以使用可变元组
#变量前面加**叫做可变长的字典，入参必须是字典

def func2(*value):
    print(value)
func2('小周','rich',1,2,3,4,5)

#两个字典的key不能一样
def func3(**value):
    print(value)
dict1 = {'a':1,'b':2,'c':3}
dict2 = {'d':4,'e':5,'f':6}
func3(**dict1,**dict2)

#当可变长元组和可变长字典的形参同时出现，将可变长元组放在可变长字典之前
def func4(*value,**kwargs):
    print(value,kwargs)
func4('小周','rich',1,2,3,4,5,**dict1,**dict2)

#python中的变量
#全局变量：定义在函数的外部，整个.py模块都能使用，作用域整个模块
#局部变量：定义在函数内部，只能在当前函数中使用


#规则二，想要在函数内部修改全部变量，必须加global关键字，global关键字可以将局部变量转换为全局变量
#当函数外部一个全局变量a，函数内部也有一个局部变量啊，在函数内部使用同名的变量，局部变量的的优先级要高于全局变量a
#规则四：全局变量如果是可变类型（列表，字典，可变集合）函数内部不用global关键字也能修改内部元素

#python中的返回值
#代码一旦碰到return返回值，则return后面的代码不会被执行
#第二个函数调用第一函数叫做函数的调用，第一个函数内部调用第一个函数叫做函数的递归



