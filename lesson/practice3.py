# coding=utf-8
"""
Author:瑞琪
Time:2025/12/25 14:32
"""

#1、存在一个文件，如test.txt文件，
# 文件中的内容如下：01 success 02 fail 03 fail 04 success 05 error
# 请使用python语言编写程序实现统计该文件中每个单词出现的个数，并保存到一个字典中。如：{"success":2,"fail":2,"error":1}
with open(r"/Users/zhouruiqi/Desktop/pythonStudy/lesson/test.txt",'r') as file:
    dict1 = {}
    list1 = file.readlines()
    for item in list1:
        list2 = item.split(' ')
        if list2[1].replace('\n','') in dict1:
            dict1[list2[1].replace('\n','')] += 1
        else:
            dict1[list2[1].replace('\n','')] = 1
print(dict1)

#2、存在一个文件，如test.txt文件，
# 文件中的已知数据如下：C4DC4D/mayaC4DC4D/suC4D/max/AE
# 使用python统计该文件中每个单词出现的个数，并保存到一个字典中，与上题意思一致
with open(r"/Users/zhouruiqi/Desktop/pythonStudy/lesson/test1.txt",'r') as file:
    dict2 = {}
    list2 = file.readlines()
    for item in list2:
        list3 = item.split('/')
        for item in list3:
            if item.replace('\n','') in dict2:
                dict2[item.replace('\n','')] += 1
            else:
                dict2[item.replace('\n','')] = 1
    print(dict2)

#3、统计一个文件中，如test.txt中存在内容的行数
with open(r"/Users/zhouruiqi/Desktop/pythonStudy/lesson/test1.txt",'r') as file:
    lines = file.readlines()
    num_lines = len(lines)
    print(num_lines)

#4、将一个文件（test.txt）中重复内容的行进行去重，并保存到另外一个文件（dcs.txt）中,并且需要保证与原文件中内容的顺序不变
with open(r"/Users/zhouruiqi/Desktop/pythonStudy/lesson/test3.txt",'r') as file,open(r"/Users/zhouruiqi/Desktop/pythonStudy/lesson/dcs.txt",'w') as file2:
    list2 = []
    for line in file:
        line = line.replace('\n','')
        if line not in list2:
            list2.append(line)
            file2.write(line + '\n')

#5、登录和注册
# 要求如下：
# 1、调用本地文件（user.txt)完成登录，如果存在则调用本地文件中用户
# 和对应的密码进行登录，用户在本地文件中的格式如：admin:123456 xiaozhou:123123
# 2、登录用户不存在则调注册函数，将注册好的用户写入本地user.txt文件中，写入不能覆盖已有用户。
# 3、用户名的长度大于等于6位，小于等于8位，用户密码大于等于6位小于等于8位。
# with open(r"/Users/zhouruiqi/Desktop/pythonStudy/lesson/user.txt",'r','w') as file:
#     user_name = input("请输入你的用户名：")
def login():
    user_name = input("请输入登录账号:")
    with open("/Users/zhouruiqi/Desktop/pythonStudy/lesson/user.txt",'r') as file:
        dict4 = {}
        lines = file.readlines()
        for line in lines:
            list2 = line.replace('\n','').split(':')
            dict4[list2[0]]=list2[1]
        if user_name in dict4:
            password = input("请输入登录密码:")
            if password == dict4[user_name]:
                print("登录成功")
            else:
                print("登录失败")
        else:
            print("用户不存在，请注册")
            print("用户注册")
            register(dict4)

def register(dict):
    dict5 = dict
    username = input("请输入用户名：")
    if dict5.__contains__(username):
        print("用户已存在")
        register(dict5)
    else:
        if len(username) in range(6, 9):
            password = input("请输入密码：")
            if len(password) in range(6,9):
                with open("/Users/zhouruiqi/Desktop/pythonStudy/lesson/user.txt", 'a') as file:
                    user_info = "{name}:{password}".format(name=username, password=password)
                    file.write('\n'+user_info)
                    print(user_info)
                print("注册成功")
                login()
            else:
                print("密码长度应该大于等于6位，小于等于8位")
                register(dict5)
        else:
            print("用户名长度应该大于等于6位，小于等于8位")
            register(dict5)
login()






