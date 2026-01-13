# coding=utf-8
"""
Author:瑞琪
Time:2025/12/25 10:46
"""

#函数分为内置函数和外置函数
#python中的内置函数

#format()：是一种格式化字符串的函数，这个函数增强了字符串格式化的功能
#基本语法：通过{}来替代以前%
# #1.按照顺序进行格式化输出
# str1 = "{} {}".format('hello','dca71','nihao')
# print(str1)
#
# #2.通过索引位进行格式化输出
# str1 = "{0} {2}".format('hello','dca71','nihao')
# print(str1)
#
# #3.通过参数名称进行格式化输出
str1 = "姓名为{name} 年龄为{age}".format(name = "rich", age = 18)
print(str1)
#
# #4.格式化输出列表
# list1 = ['小周','18']
# str1 = "姓名为{1[0]} 年龄为{0[1]}".format(list1)
#
# list1 = ['小周','18']
# list2 = ['小王',19]
# str1 = "姓名为{1[0]} 年龄为{0[1]}".format(list1,list2)
# print(str1)
#
# #5.格式化输出字典
# dict1 = {'name':'小周','age':18}
# str1 = "{name} {age}".format(**dict1)
# print(str1)
#
# #python中的zip函数
# #1.zip()函数用于将可迭代对象作为参数，将对象中对应的元素打包成一个元组，然后返回
# #由这些元组组成的列表，如果各个迭代器的元素不一致，则返回与列表长度最短的对象相同
# list1 = ['name','age','url']
# list2 = ['小周','18','https://www.baidu.com']
# list3 = list(zip(list1,list2))
# print(list3)
#
# list4 = ['name','age','url']
# list5 = ['小周','18']
# list6 = list(zip(list4,list5))
# print(list6)
#
# list1 = ['name','age','url']
# list2 = ['小周','18','https://www.baidu.com']
# list3 = list(zip(list1,list2))
# dict1 = dict(list3)
# print(dict1)
#
# #f表达式
# name = '小周'
# age = 18
# print(name+age)
# print(name*age)
# print(f"姓名为：{name} 年龄为{age}")
# print(f"name=")
#
# #python当中的匿名函数
# #lambda也叫匿名函数，单行函数
# #关键语法：lambda 参数列表 : 表达式
# #关键字lambda没有def
# #参数列表：支持无参数，单个参数，多个参数，默认参数，可变元组，可变长字典
# #表达式：执行后会自动return，不能写循环，if多分支，赋值语句
#
# #1.多个参数
# num = lambda a,b:a+b
# print(num(3,4))
#
# #常见写法
# #2.无参数
# a = lambda :100
# print(a)
#
# #3.单个参数
# lambda a:a**2
#
# #4.默认参数:
# lambda a,b = 2 :a**b
#
# #lambda的if单分支
# a = lambda x:'偶数' if x%2==0 else '奇数'
# print(a(5))
# print(a(6))
#
# #列表按照元素的绝对值排序
# #sorted的key参数接受一个函数
# # list1= [1,4,56,4,9,]
# # seq = sorted(list1,key=lambda x:abs(x))
# # print(seq)
#
# list1 = [{'name':'小周','age':18},{'name':'王五','age':17},{'name':'李四','age':20}]
# seq1 = sorted(list1,key=lambda x:x['age'])
# print(seq1)
#
# seq2 = sorted(list1,key=lambda x:x['name'],reverse=True)
# print(seq2)
#
# #结合map()函数做批量的映射处理
# list1=[1,2,3,4,5,6]
# seq1 = list(map(lambda x:x**2,list1))
# print(seq1)
#
# #两个列表对应元素相加
# list1 = [1,2,3,4,5,6]
# list2 = [7,8,9,10,11,12]
# seq1 = list(map(lambda x,y:x+y,list1,list2))
# print(seq1)
#
# list1 = [1,2,3,4,5,6]
# seq1 = list(map(lambda x:x%2 == 0,list1))
# print(seq1)

#python中的open函数
#用法：创建一个文件，并返回一个文件对象
#模式：读（r）,写（w）,追加（a）
file = open(r"/Users/zhouruiqi/Desktop/pythonStudy/lesson/test.txt",'r')
all = file.read()#读取文件中的所有内容，读取的数据类型为字符串
print(all)
all = file.readlines()#读取文件中的所有内容，读取的数据类型为列表
all = file.readline()#读取文件中的第一行的数据，数据类型为字符串
all = file.readable()#判断文件是否可读

file = open(r"/Users/zhouruiqi/Desktop/pythonStudy/lesson/test.txt",'w')
file.write('123\n')#写入的内容必须是字符串,不能是整型,\n代表换行符
file.write('456')
a = file.writable()#判断文件是否可写
file.close()#单独使用open函数不管是读，写，追加需要执行close函数关闭文件来避免内存泄露

#a,追加不会覆盖文件的内容
file = open(r"/Users/zhouruiqi/Desktop/pythonStudy/lesson/test.txt",'a')
file.write('\n123\n')#追加换行的操作
file.write('456')

#with open函数：到达语句的尾部时，会自动关闭文件
with open(r"/Users/zhouruiqi/Desktop/pythonStudy/lesson/test.txt",'r') as file:
    print(file.read())



