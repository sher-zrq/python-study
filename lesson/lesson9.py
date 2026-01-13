# coding=utf-8
"""
Author:瑞琪
Time:2025/12/27 09:06
"""

#python中的类
#1.类使用class定义
#2.类(class)是用于描述具有相同属性和方法的对象集合，它定义了该集合中每个对象所共有的属性和方法，对象是类的实例
#3.方法称为：行为，定义在类外面的叫函数，定义在类里面的叫方法
#4.属性叫做变量，实例变量和类变量，实例变量只能在实例方法中使用，不能在类方法中使用
#5.对象是类的实例，实例：实际存在的例子
#6.类变量：类中共有的属性，既可以被类调用也可以被实例（对象）所调用
#7.实例变量：是对象所独有的，只能被对象或者实例所调用
#8.类中定义方法默认空出一个tab键
#9.如果不定义构造方法就使用默认的构造方法

# class Student(object):#object成文父类，基类也是一切的父类，类名必须大写
#     #初始化方法，创建对象时会自动执行init下面的代码，给对象赋值属性
#     #self是类中所有实例方法的第一个参数，必须写
#     #self指的是当前对象本身，通过self可以访问当前对象的属性和方法
#     #调用方法时，不需要手动传入self参数，python会自动传入
#     head = 1#类中直接定义变量，叫做类变量,类变量在类内部定义，在所有方法的外部定义，属于类，类和对象都能使用这个类变量
#     hand = 2
#     def __init__(self,name,age):
#         self.name = name#self.name称为实例变量
#         # self.age = age
#         #__双下划线
#         self.__age = age#这个叫做私有变量
#     #类中定义函数叫方法，直接在类中定义函数时，这个函数叫实例对象
#     def play(self):
#         print(self.name+"去杭州")
#     #类方法
#     #@开头的为装饰器，也叫做闭包，两个函数，第一个函数返回第二个函数的调用，第二个函数在第一个函数的内部
#     #第二个函数内部写代码逻辑（装饰逻辑）
#     #装饰器的作用，在不改变原有方法的前提下给这个方法新增新的功能
#     @classmethod
#     def func1(cls):#cls代表当前方法绑定在类身上，代表类方法
#         print("这是一个类方法")
#
#     @staticmethod
#     def func2():
#         print("这是一个静态方法")
#
#     #私有变量：只能在类的内部使用，可以在类的内部调用这个私有变量
#     #可以通过创建一个实例方法来引用私有变量的结果
#     def func3(self):
#         return self.__age
#
#     #私有方法，只能在类的内部使用，可以在类的内部调用这个私有方法
#     #可以通过创建一个实例方法来引用私有变量的结果
#     def __func4(self):
#         print("这是一个私有变量")
#
#     def func5(self):
#         return self.__func4()
#
#
# #创建一个对象，实例化一个对象
# student = Student("ruiqi",23)#实例化一个对象
# student.play()#对象调用实例方法，实例方法是对象所独有的
# print(student.name)#对象调用实例变量
# print(student.hand)
#
# student.func1()#对象调用类方法
# student.func2()#对象调用静态方法
# #print(student.__age)#报错，私有变量只能在类的内部使用
# print(student.func3())
# student.func5()
#
# #Student.play()#类调用实例方法，会报错，应为实例方法是对象所独有的
# Student.play(student)#类调用实例方法，手动传入对象p进行调用
# print(Student.hand)#类调用类变量
# print(Student.head)#类调用类变量
#
# Student.func1()#类调用类方法
# Student.func2()#类调用静态方法

#python中的三大特性
#1.封装：类中不光有属性还有方法，将属性通过方法直接在类的内部操作的形式叫封装，将属性封装在类的内部
# class People(object):
#     def __init__(self,name):
#         self.__name = name
#
#     @classmethod
#     def func1(cls,newname):
#         cls.__name = newname
#
#     @classmethod
#     def func2(cls):
#         return cls.__name
#
#     def setName(self,newname):
#         self.__name = newname
#
#     def getName(self):
#         return self.__name
#
# p = People("ruiqi")
# print(p.getName())
#
# p.setName("zhao")
# print(p.getName())


#类是面向对象编程的一个重要概念，可以将数据和相关操作封装在一起，方便进行管理和维护
#类的封装主要通过以下几种方式实现
#1.私有的属性和方法：python中可以通过




#2.继承
# class Father():
#     def __init__(self,name):
#         self.name = name
#     def smoke(self):
#         print("like smoke zhonghua")
#     def drink(self):
#         print("like drink maotai")
#     def rich(self):
#         print("like rich")

# class Child(Father):
#     def __init__(self):
#         Father.__init__(self,name="rich")#继承了Father类的构造方法,重写了name这个变量
#         # super().__init__(name = "rich")#不需要传self，只需要传父类需要的参数
#         # super(Child,self).__init__(name = "ruiqi")
#     def car(self):
#         print("like car")
#     def work(self):
#         print("like work")

# f = Father()#给Father类创建一个对象
# f.smoke()
# f.drink()
# f.rich()
#
# s = Child()
# s.car()
# s.work()
# s.smoke()
# s.drink()
# s.rich()

#3.多态
#多态是以继承和重写父类的方法为前提，对所有的子类实例化产生的对象调用相同的方法，执行产生不同的结果
#一个对象的属性和行为不是由他所继承的父类决定的，而是由其本身包含的属性和方法决定的
#类的代表态同一个子类的对象调用同名的方法产生的不同结果

class Animal():
    def say(self):
        print("welcome to zoo")
    def talk(self):
        print("我是父亲")

class Dog(Animal):
    def talk(self):
        print("我是dog类")
    def speak(self):
        print("你好")

class Cat(Dog):
    def speak(self):
        print("喵喵喵")

c = Cat()
c.speak()
c.talk()
c.say()










