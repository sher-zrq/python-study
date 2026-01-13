# coding=utf-8
"""
Author:瑞琪
Time:2025/12/23 15:18
"""

#求出1+1/3+1/5+1/7+....+1/99的和
a = 0
result = 0
for i in range(1,100,2):
    a = 1/i
    result += a
print(result)
print('------------------------------------')

#使用循环语句，计算出2-10之间所有整数循环相乘的乘积  2*3*...*10 *
mul = 1
for i in range(2,10):
    mul *= i
print(mul)
print('------------------------------------')

#使用for循环打印99乘法表   1*1=1   1*2=2 2*2=4   1*3=3 2*3=6 3*3=9   ...
for i in range(1, 10):
    for j in range(1, i + 1):
        print(f"{i} * {j} = {i * j:2}", end="  ")
    print()
print('------------------------------------')

#求出指定字符串中每个字符出现的个数，并将其保存到一个字典当中，例如：hello world {"h":1,"e":1,"l":3,"o":2..}
str1 = "hello world"
char_count ={}
for char in str1:
    if char in char_count:
        char_count[char] += 1
    else:
        char_count[char] = 1
print(char_count)
print('------------------------------------')

# #实现把字符串str1 = 'duoceshi'中任意字符变为大写，需要使用输入函数输入需要变更的字符，例如:输入dcs  输出结果为："DuoCeShi"
# str1 = 'duoceshi'
# str2 = input("请输入需要改为大写的字符串：")
# new_str = ''
# for c in str1:
#     if c in str2:
#             new_str += c.upper()
#     else:
#             new_str += c
# print(new_str)

str1 = 'duoceshi'
str2 = input("请输入需要改为大写的字符串：")
# for c in str1:
#     for b in str2:
#         if b == c:
#             e = c.upper()
#             str1 = str1.replace(c,e)
#         else:
#             continue
# print(str1)

for i in str2:
    str1 = str1.replace(i,i.upper())
print(str1)
print('------------------------------------')
#求出1900-2017年中所有的闰年，并将其一个列表当中  普通闰年：能被4整除但不能被100整除的年份称为普通闰年，
# 例如：1900年不是闰年  世纪闰年：能被400整除的年份为世纪闰年
list1 = []
list2 = []
list3 = []
for i in range(1900,2018):
    if i % 4 == 0 and i % 100 !=0:
        list1.append(i)
    elif i % 400 == 0:
        list2.append(i)
    else:
        list3.append(i)
print("普通闰年有：")
for i in list1:
    print(i, end = " ")
print()
print("世纪闰年有:")
for i in list2:
    print(i, end = " ")
print()
print('------------------------------------')

#分别打印100以内的所有的偶数和奇数，并分别保存到不同的列表中
list1 = []
list2 = []
for i in range(1,101):
    if i % 2 == 0:
        list1.append(i)
    else:
        list2.append(i)
print(list1)
print(list2)
print('------------------------------------')

#请写一段python代码使用for循环实现删除一个列表中的重复元素，不能使用set函数。
# 例如：list1=[1,3,9,1,1,1,1,1,2,99,88]
list1=[1,3,9,1,1,1,1,1,2,99,88]
list2=[]
for i in list1:
    if i in list2:
        continue
    else:
        list2.append(i)
print(list2)
print('------------------------------------')

#list2 = list(dict.fromkeys(list1))////利用字典的键不能重复的特性

#list2 = [i for i in set(list1)]///列表推导式

# 9、利用for循环吧字符串user_controller_test_age转换为驼峰命名UserControllerTestAge
str1 = 'user_controller_test_age'
list1 = list(str1)
for i in range(len(list1)):
    if i == 0:
        list1[i] = list1[i].upper()
    else:
        if list1[i] == '_':
            list1[i+1] = list1[i+1].upper()
            str1 = ''.join(list1).replace('_','')
print(str1)
print('------------------------------------')

str1 = 'user_controller_test_age'
str2 = str1.upper()
list1 = str2.split('_')
str3 = ''
for i in list1:
    str3 = str3 + i

# 10、使用for循环，实现冒泡排序   给一组无规律的数据从大到小或从小到大进行排序 如：list1 = [1,8,2,88,23,90,54,21]
list1 = [1,8,2,88,23,90,54,21]
for i in range(len(list1)):
    for j in range(0,len(list1)-i-1):
        if list1[j] > list1[j+1]:
            temp = list1[j]
            list1[j] = list1[j+1]
            list1[j+1] = temp
print(list1)