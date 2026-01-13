# coding=utf-8
"""
Author:瑞琪
Time:2025/12/19 10:53
"""
#python注释用#
#python快速注释快捷键为command+/
#print()是python中默认的打印语句，有默认换行操作
#command+鼠标左键查看函数的实现逻辑
#\n换行
print('hello world')#打印结果，字符串使用''扩起来

name='hello world'#定义一个变量叫name,将hello world字符串赋值给name这个变量
print(name)#打印结果为:hello world

#定义字符串的三种方式
name1 = 123
name2 = '123'#数字字符串，使用单引号进行定义
name3 = 123.45
name4 = "123"#使用双引号进行定义
name5 = '''123'''#使三引号进行定义
bool1 = True

print(name1)
print(name2)
print(type(name1))#type函数查看变量的数据类型，str代表字符串
print(type(name2))#int代表整型
print(type(name3))#float代表浮点数（小数）
print(type(name4))#
print(type(name5))
print(type(bool1))#布尔值true/false

#python中的格式化输出把变量表达式等结合

#%s:字符串格式化输出
name6 = 'dsc'
print("%s is number one" % name6)

#%c单个字符
name7 = 'd'
print("%c is number one" % name7)

#%d:十进制整数
num = 12;
print("result is %d"%num)

#%i:十进制整数
num1 = 12;
print("result is %i"%num1)

#%o：八进制整数，满八进一
num2 = 12;
print("result is %o"%num1)#结果为14

#%x:十六进制整数:123456789abcdef
num3 = 12;
print("result is %x"%num3)#result为c

#%f:浮点数
num4 = 12;
print("result is %f"%num4)#结果num1 = 12;

name8 = "多测师"
num5 = 8
print("这个基金的收益率为：%d%%" % num5)#这个基金的收益率为：8%
print("%s is number %d"%(name8,num5))#多测师 is number 8

#单引号，双引号，三引号的包含关系

#单引号
#单引号里可以包含双引号，但是不能包含单引号以及三引号
print('duoceshi is "number" one')#duoceshi is "number" one
#print('duoceshi is 'number' one')单引号不能包含在单引号里
#print('duoceshi is '''number''' one')三引号不能包含在单引号里

#双引号
print("duoceshi is 'number' one")#双引号里可以包含单引号
print("duoceshi is '''number''' one")#双引号里可以包含三引号
#print("duoceshi is "number" one")#双引号不可以包含自身

#三引号：一般用于做注释
print('''duoceshi is 'number' one''')#三引号里可以包含单引号
print('''duoceshi is "number" one''')#三引号里可以包含双引号
#print('''duoceshi is '''number''' one''')#三引号不可以包含自身

#操作练习
number1=123
firstname="zhouruiqi"
print("my first name is %s" % firstname)
print("my grade is %d" % number1)

#pyhton中的变量命名规则
#1.变量由，字母、数字、下划线组成，必须由字母开头，需要区分大小写，不能用数字命名
#正确的变量命名
abc___ = 0
__abc = 1#有特殊意义，一般在类中表示私有
name=2
Name=3#首字母大写有特殊意义，一般表示类
NAME=5#有特殊意义，一般表示常量（表示不会变的量）
user_name= 6
User_Name=7#驼峰命名法

#错误命名（关键字不能作为变量如if else）
#if=0
#else=0
#123abc=2

#查看python中的关键字
import keyword#导入keyword模块
print(keyword.kwlist)

#python中的输入函数input()
#name = input("please input your name:")
#print(name)

#将输入的123转换为int类型
#name = int(input("please input your name:"))
#print(name)
#print(type(name))

#python中的算术运算符
a = 6
b = 5
print(a+b)#11
print(a-b)#1
print(a*b)#30
print(a/b)#1.2
print(a//b)#1
print(a%b)#1 取余，只取余数
print(a**b)#7776(a的b次方)

a = 6
b = 5
a+=b#把a+b的值赋值给a结果显示为11
print(a)

a = 6
b = 5
a-=b#把a-b的值赋值给a
print(a)

a = 6
b = 5
a*=b#把a*b的值赋值给a
print(a)

a = 6
b = 5
a/=b#把a/b的值赋值给a
print(a)

a = 6
b = 5
a%=b#把a%b的值赋值给a
print(a)

a = 6
b = 5
a**=b#把a**b的值赋值给a
print(a)

a = 6
b = 5
a//=b#把a//b的值赋值给a
print(a)

#比较运算符
c = 9
d = 5
e = 8
print(a>b)#False
print(a<c)#True
print(a == b)#False
print(a != b)#True


print("---------")
#逻辑运算符
a = 6
b = 5
c = 9
#and需要两者为True则为真
print(a>b and a>c)
print(a>b and a<c)
#or只需要一个为真则为真
print(a<b or a>c)
print(a>b or a>c)
#not表示否定
print(not a>b)
print(not a==b)


#pyhton中的成员运算符
list1=['test','dcs71',11,22,33,44]
print('dcs71' in list1)
print('dcs71' not in list1)
print(not 888 in list1)


#位与预算符
#1TB=1024GB
#1GB=1024MB
#1MB=1024KB
#1KB=1024BYTE
#1BYTE=8BIT
#167的二进制
#10111011十进制
a=11
b=5
print(a&b)#按位与
print(a|b)#按位或
print(a^b)#按位异或
print(~a)#按位取反-(x+1)
print(a<<2)#左移（高位丢弃低位补零如11（00001011）左移后（00010110））
print(a>>2)#右移（低位丢弃高位补零如11（00001011）右移后（00000101））

#python中的索引（下标）
#索引的定义：可以直接使用索引来访问序列中的元素，索引分为正向索引和负向索引
#正向索引从0开始，从左往右开始
#负向索引从-1开始，从右往左开始
str1 = "asdfghjkl"
print(str1[0])#正向索引
print(str1[7])
#print(str1[9])索引越界报错：IndexError（下标溢出）
print(str1[-1])#负向索引
print(str1[-5])
print(len(str1))

























