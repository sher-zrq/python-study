# coding=utf-8
"""
Author:瑞琪
Time:2025/12/23 09:04
"""
from operator import index


#九九乘法表
def Multiplication_Table():
    for i in range(1,10):
        for j in range(1,i+1):
            print(f"{i} * {j} = {i * j:2}", end = "  ")
        print()

#python中常见的语句
#1.python中常见的逻辑语句
#if条件判断语句单分支，多分支：
#if条件判断语句但分支

#pyhon中的三目运算
# name = input("请输入你的名字：")
# print("123") if name == "admin" else print("321")

# dict1 = {"name": "ruiqi", "age": 23}
# if dict1.__contains__("class") is True:
#     print(dict1)
# else:
#     dict1.setdefault('class', 'dcs71')
#     print(dict1)
#将上面的语句改为三目运算
# dict1 = {"name": "ruiqi", "age": 23}
# print(dict1) if dict1.__contains__("class") is True else dict1.setdefault('class', 'dcs71'),print(dict1)
#
#
# #练习二
# name = input("请输入用户名:")
# password = input("密码:")
# if name == "admin":
#     if password == "123456":
#         print("登录成功")
#     else:
#         print("您输入的密码有误，请重新输入密码")
# else:
#     print("用户错误、请重新输入")

#pyhon中的while循环
# num = 1
# while num <= 100:
#     num += 1
# print(num)
#
# num = 1
# sum = 0
# while num <= 100:
#     sum += num
#     num += 1
# print(sum)

#1.求出1-100奇数之和
# num = 1
# sum = 0
# while num <= 100:
#     if num % 2 != 0:
#         sum += num
#     num += 1
# print(sum)
#
# #2.1-100偶数之和
# num = 1
# sum = 0
# while num <= 100:
#     if num % 2 == 0:
#         sum += num
#     num += 1
# print(sum)
#
# #3.1-100奇数之和减去偶数之和
# num = 1
# sum_1 = 0
# sum_2 = 0
# while num <= 100:
#     if num % 2 != 0:
#         sum_1 += num
#     else:
#         sum_2 += num
#     num += 1
#     a = sum_1 - sum_2
# print(a)

#python中的for循环==遍历
#for循环和range函数结合使用，for循环后面都要加上冒号
# for i in range(1,10):
#     print(i ,end = "")

# for i in range(1,10,1):#步长不写默认为1，写2隔两个取一个值，步长值为正从左往右取，步长值为负数则从右往左取值
#     print(i ,end = " ")
# print()
# #for结合len()函数和rang()函数
# list1 = [1,2,3,4,5,6,7,8,9,10]
# print(len(list1))

# #用for循环求出1-100的奇数之和
# sum = 0
# for i in range(1,101):
#     if i % 2 != 0:
#         sum += i
# print(sum)
#
# sum = 0
# for i in range(2,101,2):
#     sum += i
# print(sum)
#
# #可以被遍历的对象有哪些
# #整型无法被遍历
# #字符串可以进行遍历
# str1 = "helloworld"
# for i in str1:
#     print(i, end = "")
# print()
# #遍历列表
# list1 = [1,2,3,4,5,6,7,8,9,10,'name','class']
# for i in list1:
#     print(i, end = " ")
# print()
#
# #遍历元组
# tuple1 = (1,2,3,4,5,6,7,'name','class')
# for i in tuple1:
#     print(i, end = " ")
# print()
#
# #遍历字典
# dict1 = {"name":"ruiqi","age":23}
# for key,value in dict1.items():
#     print(key,value,end = " ")
# print()
#
# for k in dict1.keys():
#     print(k, end=" ")
# print()
#
# for v in dict1.values():
#     print(v, end=" ")
# print()
#
# #遍历可变集合
# str1 = "helloworld"
# set1 = set(str1)
# for i in set1:
#     print(i, end = " ")
# print()
#
# froset1 = frozenset(str1)
# for i in froset1:
#     print(i, end = " ")
# print()

#练习：通过for循环，循环打印出字符串duoceshi每个字符以及对应的索引位，并进行格式化输出
# str2 = "duoceshi"
# for i in str2:
#     a = str2.find(i)
#     # print(i+'对应的索引位为'+str(a))
#     #print(f"{i}对应的索引位为:{a}")
#     print('%s对应的索引位为:%d'%(i,a))

#python中的continue语句和break语句
#continue用于跳过当前的循环剩余的代码，并直接开始下一轮循环
for i in range(10):
    if i == 6:
        continue
    print(i,end=" ")
print()
#break语句用于完全终止包含他的循环
for i in range(10):
    if i == 6:
        break
    print(i,end=" ")


