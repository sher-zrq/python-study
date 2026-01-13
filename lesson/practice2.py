# coding=utf-8
"""
Author:瑞琪
Time:2025/12/24 14:34
"""

#1、定义一个函数，在函数体中完成以下逻辑：
# 将字符串类似："K:1|k3:2|k2:9|....|kn:m"处理成key:value的形式保存到一个字典中，如：{"k":"1","k3":"2","k2":"9"...}
def changeToDict(str):
    dict1 = {}
    list1 = str.split('|')#['K:1', 'k3:2', 'k2:9', 'kn:m']
    print(list1)
    for i in list1:
        print(i)
        list2 = i.split(':')
        print(list2)
        dict1[list2[0]] = list2[1]
        dict1.setdefault(list2[0],list2[1])
    return dict1

#2、定义一个函数，在函数体中完成以下逻辑:分析数字规律：1 1 2 3 5 8 13 21 34，使用python语言将满足该规律的数字添加到一个列表中
def fibonaci_list(n):
    fibonaci_list = []
    a = 1
    b = 1
    for i in range(0,n):
        i += 1
        fibonaci_list.append(a)
        a = b
        b = a + b
    return fibonaci_list

#3、先定义一个字典用来存放用户名和密码，如dic1 = {"admin":"123456","xiaozhou":"654321"},要求如下：
# 1、从字典纵获取用户信息完成登录，登录时判断用户是否存在，存在则直接登入
# 2、如果输入的登录用户判断不再字典内，则调用注册函数，完成该用户的注册，注册完成后将用户名与密码保存到字典中
dict1 = {"admin":"123456","xiaozhou":"654321"}
def loginJudge():
    username = input("请输入用户名：")
    if dict1.__contains__(username):
        password = input("请输入用户密码：")
        if password == dict1[username]:
            print("登录成功")
        else:
            print("登录失败")
            loginJudge()
    else:
        print("用户不存在，请完成注册")
        register()
        loginJudge()

def register():
    username = input("请输入用户名：")
    password = input("请输入密码：")
    checkPassword = input("请确认密码：")
    if dict1.__contains__(username):
        print("用户已存在")
    else:
        if password == checkPassword:
            dict1[username] = password
            print("注册成功，重新登录")
        else:
            print("两次密码不一样，重新输入")
            register()

#4、定义一个函数，在函数体内完成以下逻辑：
# 使用python将指定字符串如："aaabbbcsdkjdksabbbabaabbbb"中的"ab"串删除，删除过后的数据为：csdkjdksbbbb
def delectStr(str1,str2):
    if str2 not in str1:
        return str1
    str1 = str1.replace(str2,"")
    return delectStr(str1,str2)

#5.定义一个函数，将所有的水仙花数保存到一个列表中
# 水仙花数：一个三位正整数，其按位立方之和等于该数本身，则该数为水仙花数。 例如：153=1**3 + 5**3 + 3**3*
# def determineNarcissisticNumber(a):
#     str1 = str(a)
#     sum = 0
#     for i in str1:
#         i = int(i)
#         sum = sum + i*i*i
#     if sum == int(str1):
#         return print("是水仙花数")
#     else:
#         return print("不是水仙花数")

def determineNarcissisticNumber():
    for i in range(100,1000):
        a = i//100
        b = (i//10)%10
        c = i%10
        if a**3+b**3+c**3 == i:
            print(i)

#6.使用递归调用的方法求出n的阶乘。  如4的阶乘为：4*3*2*1=24
def factorial(n):
    if n == 1 or n == 0:
        return 1
    else:
        return n * factorial(n-1)

#7.定义一个函数，在函数体内完成以下逻辑：  有如下url地址，要求实现截取"?"后面的数据，并将数据以"key:value"的形式保存到一个字典当中
# 如： https://www.baidu.com/s?ie=utf-8&f=8&rsv_bp=1&rsv_idx=1&tn=baidu&wd=duoceshi
# 保存到字典中的结果为：{"ie":"utf8","f":"8","rsv_bp":"1","rsv_idx":"1","tn":"baidu","wd":"duoceshi"}
# 并最终通过get(key)的方式取出对应的value值。
def readUrl(url):
    dict1 = {}
    list_url = url.split('?')
    print(list_url)
    list1 = list_url[1]
    list2 = list1.split('&')
    print(list2)
    for j in list2:
        list3 = j.split('=')
        dict1[list3[0]] = list3[1]
    return dict1

#8.题目：传入一个json串, 返回一个字典, 字典只取出json最底层的数据, 中间如果有字典格式的字符串也需要进行处理,
# 请以下面的数据为例, 请用递归的方法实现。数据输入json = {"a": "aa", "b": [{"c": "cc", "d": "dd"}, {"f": {"e": "ee"}}]}
# 输出：dic = {'a': 'aa', 'c': 'cc', 'e': 'ee', 'd': 'dd'}
def readJson(json,dict1 = None):
    if dict1 is None:
        dict1 = {}
    for key,value in json.items():
        if isinstance(value,dict):
            return readJson(value,dict1)
        elif isinstance(value,list):
            for i in value:
                readJson(i,dict1)
        else:
            dict1[key] = value
    return dict1

# def readJson(json,dict1=None):
#     if dict1 is None:
#        dict1 = {}
#     if isinstance(json, dict):
#         for key,value in json.items():
#             if not isinstance(value,(dict,list)):
#                 dict1[key] = value
#             else:
#                 readJson(value, dict1)
#     elif isinstance(json, list):
#         for i in json:
#             readJson(i,dict1)
#     return dict1

#函数调用
#第一题
# str1 = "K:1|k3:2|k2:9|kn:m"
# dict2 = changeToDict(str1)
# a = changeToDict(str1)
# print(a)


# print(changeToDict("K:1|k3:2|k2:9|kn:m"))

#第二题
#print(fibonaci_list(15))

#第三题
#loginJudge()

#第四题
# str1 = "aabbcsdkjdksbbabbb"
# str2 = 'ab'
# a = delectStr(str1,str2)
# print(a)
# #print(delectStr('aaabbbcsdkjdksabbbabaabbbb','ab'))

#第五题
#determineNarcissisticNumber()

#第六题
#print(factorial(5))

#第七题
print(readUrl('https://www.baidu.com/s?ie=utf-8&f=8&rsv_bp=1&rsv_idx=1&tn=baidu&wd=duoceshi'))
#print(readUrl("https://www.baidu.com/s?ie=utf-8&f=8&rsv_bp=1&rsv_idx=1&tn=baidu&wd=fiddler&fenlei=256&rsv_pq=0xbe042ac500018339&rsv_t=6f6ck%2BPE2HswCDlOILDdIDXoi%2BQRmvDZ4FeeYd%2FBVc9nrtclqt6JhtMi4wAh&rqlang=en&rsv_enter=1&rsv_dl=tb&rsv_sug3=13&rsv_sug1=12&rsv_sug7=100&rsv_btype=i&prefixsug=fiddler&rsp=3&inputT=8498&rsv_sug4=15155"))

#第八题
# json = {"a": "aa", "b": [{"c": "cc", "d": "dd"}, {"f": {"e": "ee"}}]}
# print(readJson(json))







