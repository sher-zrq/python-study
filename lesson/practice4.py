# coding=utf-8
"""
Author:瑞琪
Time:2025/12/26 15:35
"""
import os
import re
import random
import string

#1、使用os模块编写一个递归函数，打印出指定目录下所有的文件的绝对路径
def find_path(path):
    fileList = os.listdir(path)
    list1=[]
    for file in fileList:
        path1 = os.path.join(path, file)
        if os.path.isfile(path1):
            list1.append(path1)
        else:
            find_path(path1)
    return list1

#2、用正则匹配实现统计D:\dcs62\homework\test.txt文件中指定字符的行数，如统计文件中“python”这个字符存在多少行
   # pythonerrorsadsjk
   # warningpythonahjdjerror
   # warning
   # erroraksdapythonakjshajsk
# def find_python(path):
#     with open(path, 'r') as f:
#         count = 0
#         for line in f:
#             line = line.replace('\n','')
#             if re.search('python',line):
#                 count += 1
#         return count

def find_python(*value):
    with open("/Users/zhouruiqi/Desktop/pythonStudy/lesson/test4.txt", 'r') as f:
        list1 = f.readlines()
        dict1 = {}
        count = 0
        for i in value:
            for j in list1:
                list2 = re.findall(i,j)
                if list2 != []:
                    count+=1
            dict1.setdefault(i,count)
        return dict1

#3、使用正则完成市面上手机号码规则的编写，要求如下：随机生成11位数，然后通过正则匹配出符合手机号码的字符
def get_phone():
    while True:
        number = ''.join(random.choices(string.digits, k=11))
        if checkPhone(number):
            return number

def checkPhone(number):
    if re.match('^1[3-9]\\d{9}',number):
        return True
    else:
        return False

#4、用正则实现写一段代码统计D:\pythonProject\lesson\test1.txt文件中指定单词的个数，并以键值对的形式保存到字典当中
   # pythonerrorsadsjk
   # warningpythonahjdjerror
   # warning
   # erroraksdapythonakjshajsk
def get_words_count(*key):
    words_count = {}
    with open("/Users/zhouruiqi/Desktop/pythonStudy/lesson/test4.txt", 'r') as f:
        # str1 = f.read()
        # str1 = str1.replace('\n','')
        # list1 = re.findall('python',str1)
        # words_count['python'] = len(list1)
        # list2 = re.findall('error', str1)
        # words_count['error'] = len(list2)
        # list3 = re.findall('warning', str1)
        # words_count['warning'] = len(list3)
        dict1 = {}
        str1 = f.read()
        for i in key:
            list1 = re.findall(i,str1)
            count1 = list1.count(i)
            dict1.setdefault(i,count1)
        print(dict1)

#求出今天是今年的第几天
import datetime
today = datetime.datetime.today()
day = today.timetuple().tm_yday
print(f"今天是今年的第{day}天")


# #第一题
# a = find_path("/Users/zhouruiqi/Desktop/pythonStudy/lesson")
# for i in a:
#     print(i)

#第二题
# dict1  = find_python('python')
# print(dict1)
#
# #第三题
# print(get_phone())
#
# #第四题
get_words_count('error')


