# coding=utf-8
"""
Author:瑞琪
Time:2025/12/22 09:04
"""

#python当中的切片
#定义：切片是指对操作的对象截取其中的一部分的操作，字符串，列表，元组都支持切片操作
#切片语法：[start_index,end_index,step];start_index代表起始位置，end_index结束索引，step表示步长值
#步长值不写默认为1，且步长值不能为0
#注意：切片操作是指按照步长值，截取从索引到结束索引，但是不包括结束索引，也就是结束索引减一的所有元素
#1.切片包含起始索引，不包含结束索引
#2.step如果不写默认为1，代表依次取值，为2则隔一个值取一个值，为3则隔两个取一个值
#3.step如果为正数从左往右取，如果为负数，从右往左取
str1 = "asdfghjklop"
print(str1[2:3])#d
print(str1[4:8])#ghjk
print(str1[1:])#sdfghjklop
print(str1[:4])#asbf
print(str1[2:4:1])#df
print(str1[1:8:2])#sfhk
print(str1[1:8:3])#sgk
#print(str1[-1:-5])#没有结果，应为步长值默认为1，
print(str1[-1:-5:-1])#polk
print(str1[2::-1])#dsa
#print(str1[-7:-2:-1]) 取不到值，步长值为负数，从右往左取值，取不到负二
print(str1[-7:-2])#ghjkl
print(str1[::-1])#切片当中的反转
print(str1[::])#asdfghjklop

#python当中的字符串函数
#1.capitalize()将首字母变为大写
str2 = "user_name"
str3 = "username"
print(str2.capitalize())#User_name
print(str3.capitalize())#Username

#2.title()将首字母变为大写，如果
str2 = "user_name"
str3 = "username"
print(str2.title())#User_Name
print(str3.title())#Username

#3.count()：统计字符串中某个字符出现的次数
str4="gshdgwuegvhjchaijias"
print(str4.count("g"))#3

#4."*".join():将集合中的字符按照自定义的分隔符*进行拼接
str5="shifjsnakhohq"
str6="!".join(str5)
print(str6)#s!h!i!f!j!s!n!a!k!h!o!h!q

#5.split():把字符串通过执行的标识符进行分割
str1="user_name"
str2="username"
print(str1.split("_"))#['user', 'name']
print(str2.split("_"))#['username']
str3=str1.split("_")
print(type(str3))#<class 'list'>
print(str3)

#6.字符串相加(字符串与整形不能相加)，字符串与字符串可以通过加号来进行拼接
str1 = "user_name"
str2 = "username"
print(str1+str2)

#练习，将user_name转化为UserName
str1 = "user_name"
str1 = str1.title()
print(str1)
result = "".join(str1.split("_"))
print(result)
#直接使用replca函数
result1 = str1.replace("_", "")
print(result1)

#7.strip()删除字符串中以xxx开头或以xxx结尾的字符,会把strip函数里的字母单独拿出来删除
str1 = "sgudsghdhxvcjxzhkhidvhzkkkkk"
str2 = str1.strip("kk")#sgudsghdhxvcjxzhkhidvhz
print(str2)
str1 = "asdashhhhsdfasasasa"
str2 = str1.strip("as")#dashhhhsdf
print(str2)

#8.lstrip:删除以xxx开头的字符
str1 = "asdashhhhsdfasasasa"
str2 = str1.lstrip("as")
print("lstrip:"+str2)

#9.rstrip：删除以xxx结尾的字符
str1 = "asdashhhhsdfasasasa"
str2 = str1.rstrip("as")
print("lstrip:"+str2)

#10.startswith()判断字符串是否以xxx开头
str1 = ('abcdefghijkl')
print(str1.startswith("ab"))
print(str1.endswith("kl"))

#11.endswith()判断字符串是否以xxx结尾
str1 = ('abcdefghijkl')
print(str1.startswith("ab"))
print(str1.endswith("kl"))

#12.find()：搜索字符串中某个字符的索引位，从左往右开始搜索，一但找到符合要求的字符，则马上停止搜索，并返回这个字符的索引位（正索引）
str1="abcdefghijklmn"
num = str1.find("a")
print(num)#0

#13.refind()：搜索字符串中某个字符的索引位，从左往右开始搜索，一但找到符合要求的字符，则马上停止搜索，并返回这个字符的索引位（正索引）
str1="abcdefghijklmn"
num = str1.find("i")
print(num)#8

#14.replace()函数:替换字符串中指定的字符
str1= "helloworld"
str2 = str1.replace("l", "dcs")#全部替换，将所有字符l替换为dcs
str3 = str1.replace("l", "dcs",2)#2代表替换两次
print(str2)
print(str3)

#15.lower()将字符串中所有英文字符变为小写
str1 = "shuabjekBDhkak"
print(str1.lower())

#16.upper()将字符串中的所有英文字符变为大写
str1 = "sguyaNSJWLOns"
print(str1.upper())

#17.isdigit()判断字符串中所有的字符是否都为数字字符
str1 = "shuwebwjb123"
str2 = "1782736"
print(str1.isdigit())
print(str2.isdigit())

#18.isalpha()判断字符串中的字符是否都为英文或者中文字符
str1 = "shuwebwjb123"
str2 = "1782736"
str3 = "shudbsjdb瑞琪"
print(str1.isalpha())
print(str2.isalpha())
print(str3.isalpha())

#19.isalnum()判断字符串中的字符是否都有英文或中文或数字字符
str1 = "shuwebwjb123"
str2 = "1782736"
str3 = "shudbsjdb瑞琪"
print(str1.isalnum())
print(str2.isalnum())
print(str3.isalnum())

#20.islower()判断字符串中的所有英文字符是否都为小写
str1 = "new_name"
str2 = "New_name"
print(str1.islower())
print(str2.islower())

#21.isupper()判断字符串中所有的英文字符是否都为大写
str1 = "new_name"
str2 = "New_name"
str3 = "NEWNAME"
print(str1.isupper())
print(str2.isupper())
print(str3.isupper())

#22.istitle()判断首字母是否都为大写
str1 = "new_name"
str2 = "New_Name"
str3 = "Newname"
print(str1.istitle())
print(str2.istitle())
print(str3.istitle())

#python当中的列表
#定义:列表是一组有序存储的数据，也是python中常见的序列之一，序列每一个元素都有对应的索引位
#列表的表达式：[]
#list()函数定义
#定义一个列表的第一种方式
list1 = ["test","china",1,2,3,4,["list1","dcs71"]]
print(list1[6])
print(list1[0::])#['test', 'china', 1, 2, 3, 4, ['list1', 'dcs71']]
print(list1[6][0])# 取出list1中["list1","dcs71"]索引位为0的元素
#定义一个列表的第二种方式
str1="helloworld"
list1=list(str1)
print(list1)#['h', 'e', 'l', 'l', 'o', 'w', 'o', 'r', 'l', 'd']

#1.对列表进行赋值：通过索引进行赋值
str1 = "hello"
list1=list(str1)
list1[0] = "dcs71"#将dcs71这个字符串赋值给到list1这个列表中索引位为0的位置，原来的内容会被覆盖
print(list1)

#2.对列表进行赋值：通过切片进行赋值
str1 = "hello"
list1=list(str1)
list1[2:20]="dcs71"#将dcs71中的每个字符替换掉list1原列表中索引位在2-20之间的元素
print(list1)

#列表当中常用的函数
#3.append()：可以在列表的后面添加一个任意类型的数据(添加的元素作为一整个元素添加到列表最后面)
list1 = ["test","dcs72","china",888,99]
list2 = ['aa','bb','cc']
list1.append("dcs010")
list1.append(list2)
print(list1)

#4.extend():向列表中增加新的元素，一般用来将两个列表合并（将序列中的每个单独的元素添加到列表后面）
list1 = ["test","dcs72","china",888,99]
list2 = ['aa','bb','cc']
list1.extend("dcs010")
list1.extend(list2)
print(list1)

#5.insert()：向列表指定位置插入一个数据
list1 = ["test","dcs72","china",888,99]
list1.insert(3,'dcs')#往列表中索引位为3到位置插入一个数据，原来在索引位为3到位置的元素往后挪
print(list1)

#6.index()：查看列表中某个元素的索引位,从左往右查找，找到第一个符合要求的则停止查找
list1 = ["test","dcs72","china",888,99]
num = list1.index("china")
print(num)

#7.remove():删除列表中某个指定的元素,如果列表找到那个有多个相同的元素则删除最前面的元素
list1 = ["test","dcs71","china",888,99,'dcs71']
list1.remove('dcs71')
print(list1)

#8.python当中的删除保留关键字：del
list1 = ["test","dcs71","china",888,99,'dcs71']
del list1[2]
print(list1)
del list1#删除整个列表

#9.sort():从小到大进行排序,当列表中同时存在多种数据则无法使用sort()函数进行排序，并生成一个新的列表
list1 = ["test","dcs71","china",'dcs71']
list2 = [99,45,1,11,3]
list1.sort()
list2.sort()
print(list1)
print(list2)

#10.sorted():将对应的列表中的元素进行降序或者升序排序，并生成一个新的列表
list1 = [99,45,66,11,3]
list2 = sorted(list1,reverse=True)#降序排序
list3 = sorted(list2,reverse=False)#升序排序
print(list2)
print(list3)

#11.reverse()：将对应的列表中所有的元素反转输出，在原来的列表基础上操作
list1 = ["test","dcs71","china",888,99,'dcs71']
print(id(list1))
list1.reverse()
print(list1)
print(id(list1))

#12.切片反转，会产生一个新的列表
list1 = ["test","dcs71","china",888,99,'dcs71']
list2 = list1[::-1]
print(list2)

#13.pop函数：取出列表中的元素
#默认移除序列中最后一个元素，并返回元素的值
#pop函数是唯一一个既能改变列表元素又有返回值的函数
list1 = ["test","dcs71","china",888,99,'dcs71']
name1 = list1.pop()
name2 = list1.pop(3)#根据索引值取出列表中的元素，并赋值给到新的变量
print(name1)
print(name2)

#python中的元组：tuple()
#定义：是python中常用的数据结构
#元组由不同的元素组成，每个元组可以存储不同类型的数据
#元组是“写保护”的，元组做工的元素作为一个整体，创建后不能被修改
#表达式：tuple(1,)

#定义一个元组第一种方式
tuple1 = ('test','name','dcs71',88,99)
print(tuple1)

#定义一个元组的第二种方式
str1 = "hello world"
tuple1 = tuple(str1)
print(tuple1)

#当元组只有一个元素的时候，需要在这个元素的后面加上一个，
tuple1 = (1)
tuple2 = (1,)

str1 = "hello"
tuple1 = tuple(str1)
print(tuple1[2])#可以使用索引
print(tuple1[2:])#可以使用切片
#tuple[0] = 'dcs71'#元组不支持赋值操作

#对元组进行间接的修改
tuple1 = (1,22,44,66,77,88)

#元组当中的函数
#1.count()：进行元组中某个元素的个数
tuple1 = ('dcs',11,'dcs',88,99,'test')
num = tuple1.count('dcs')
print(num)

#2.index()函数：查询元组中某个元素的索引位
tuple1 = ('dcs',11,'dcs',88,99,'test')
num = tuple1.index('dcs')
print(num)

#有序序列和无序序列
#有序序列表示可以通过索引从序列中获取元素
#无序序列表示序列中的元素没有索引位

#可变序列和不可变序列
#不可变序列的元素内存地址无法被修改（字符串，整形，元组）
#可变序列的元组的内存地址可以被修改（列表，字典，集合）

#元组和列表的区别
#1.元组不可变，列表可变，因为元组中元素的内存地址不可变
#2.元组使用小括号定义，且元组只有一个元素的时候需要在这个元素后面加上逗号
#3.列表用[]定义
#4.列表可变所以内存中需要预留一些额外的空间方便添加元素，所以相对元组占用的内存较大
tuple1 = ('dcs',11,'dcs',88,99,'test',['aa','bb','cc'])
print(id(tuple1))
tuple1[6][0] = 'dcs111'
print(tuple1)
print(id(tuple1))

#python中的字典
#定义：字典是一种可变的容器模型，可以存储任意类型的对象，字典由键值对组成
#每个键值key:value用冒号进行分割，每个键值对之间使用逗号进行分割，整个字典包含在{} 中
#字典是无序的，字典都是以键值对形式存在，先键后值，键唯一值不唯一
#字典的表达方式：{}
#字典的第一种定义方式：直接使用{}来定义字典
dict1 = {"name":"ruiqi","age":23}
print(dict1)

#定义字典的第二种方式：使用dict()函数
#只有当一个列表或元组中存在一个或者多个元素，并且每个元素的数据类型都为元组或者列表，且里面的每个元组元素或列表中的元素，只有两个的时候才能使用dict函数生成字典
list1 = [('name','小周'),('age',23)]
list2 = [['name','小周'],['age',23]]
tuple1 = (('name','小周'),('age',23))
tuple2 = (['name','小周'],['age',23])

dict1 = dict(list1)
dict2 = dict(list2)
dict3 = dict(tuple1)
dict4 = dict(tuple2)
print(dict1)
print(dict2)
print(dict3)
print(dict4)

#字典中的函数
#1.设置键值对
dict1 = {"name":"ruiqi","age":23}
dict1['class']='dcs71'
dict1['age'] = 20#当原字典中存在设置的键值时，会将之前的键对应的值进行覆盖
print(dict1)

#2.取出字典中的键
dict1 = {"name":"ruiqi","age":23}
for i in dict1:
    print(i)

dict1 = {"name":"ruiqi","age":23}
for i in dict1.keys():
    print(i)

#3.取出字典中的值
dict1 = {"name": "ruiqi", "age": 23}
for i in dict1.values():
    print(i)

for i in dict1:
    print(dict1[i])

#4.取出字典中的键值
dict1 = {"name": "ruiqi", "age": 23}
for k,v in dict1.items():
    print(k,v)

for i in dict1:
    print(i,dict1[i])

#5.设置键值对：setdefault()
#如果插入的键值对在字典中已经存在，则插入不生效，当只添加键不添加值，则插入的键的对应的值为None
dict1 = {"name": "ruiqi", "age": 23}
dict1.setdefault('class', 'dcs71')
print(dict1)

#6.del关键字
dict1 = {"name": "ruiqi", "age": 23}
del dict1['age']
print(dict1)
del dict1

#for循环的过程我们称之为遍历
#能被for循环遍历的对象称之为可迭代对象

#7.pop函数:取出字典中指定键对应的值
dict1 = {"name": "ruiqi", "age": 23}
print(dict1.pop('age'))

#8.clear函数：清空掉字典中所有的键值对，并返回一个空的字典
dict1 = {"name": "ruiqi", "age": 23}
dict1.clear()
print(dict1)#{}

#9.get函数：取出字典中指定键对应的值
dict1 = {"name": "ruiqi", "age": 23}
print(dict1.get('age'))
print(dict1.get('id'))#返回None

#10.fromkeys函数：初始化一个字典
dict1 = {}.fromkeys(['name','age'])#初始化一个字典，给这个字典设置两个初始的值，不设置默认值，则默认会给两个键设置为None
dict2 = {}.fromkeys(['name','age'],'ruiqi')#初始化一个字典设置两个初始的键，给字典中的每一个键设置一个初始的值，值为ruiqi
print(dict1)
print(dict2)

#11.__contains__():判断字典中是否存在某个键
dict1 = {"name": "ruiqi", "age": 23}
print(dict1.__contains__("age"))
print(dict1.__contains__("id"))

#判断字典中有没有class这个键，如果有则打印字典没有则添加
dict1 = {"name": "ruiqi", "age": 23}
if dict1.__contains__("class") is True:
    print(dict1)
else:
    dict1.setdefault('class', 'dcs71')
    print(dict1)

#12.popitem()：会默认取出字典中最后一组键值对，并将该键值对保存在一个元组中,返回并删除字典中的最后一对键和值。
dict1 = {"name": "ruiqi", "age": 23}
name = dict1.popitem()
print(name)
print(dict1)
dict1.popitem()
#dict1.popitem()#如果字典是一个空字典，调用popitem会报错
print(dict1)

#13.update：将两个字典合并
dict1 = {"name": "ruiqi", "age": 23}
dict2 = {"class":"dcs71"}
dict3 = {"name":"xiaowang"}
dict1.update(dict2)
dict1.update(dict3)#如果要更新的字典中的键在原字典中存在，则默认覆盖掉原字典的键值对
print(dict1)

#python当中的集合
#集合的主要功能是去重
#集合分为可变集合和不可变的集合
#可变集合：用set()表示，集合中的内容可以改变，是一个可变的数据类型
#不可变集合：用frozenset()表示，是一个不可变的数据类型
#集合是无序的

#可变集合
str1 = 'hello'
set1 = set(str1)
print(set1)

#1.add():向可变集合增加一个元素
str1 = 'hello'
set1 = set(str1)
set1.add('dcs71')
print(set1)

#2.clear()：清空可变集合中所有的元素
str1 = 'hello'
set1 = set(str1)
set1.clear()
print(set1)

#3.remove函数:指定删除一个函数
str1 = 'hello'
set1 = set(str1)
set1.remove('l')
print(set1)

#4.pop函数:随机取出一个元素
str1 = 'hello'
set1 = set(str1)
set1.pop()
print(set1)

#5.copy()函数：赋值一个可变集合
str1 = 'hello'
set1 = set(str1)
print(set1)
set2 = set1.copy()
print(set2)

#不可变集合
str1 = 'hello'
fro1 = frozenset(str1)
print(fro1)

#isinstance()用于判断一个对象是否是一个已知类型的对象
a = 1
print(isinstance(a,int))#True
print(isinstance(a,(int,float,str,list)))#True
