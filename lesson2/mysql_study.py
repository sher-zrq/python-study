# coding=utf-8
"""
Author:瑞琪
Time:2026/1/9 17:22
"""

# import pymysql

# #通过pymysql中的connect函数创建一个数据库的连接对象
# db = pymysql.connect(host='43.134.133.119',
#                      port=3307,
#                      user='root',
#                      password='123456',
#                      database='dcs71',
#                      charset='utf8')
# #通过数据连接对象调用cursor()方法，实例化一个游标对象
# #游标对象有两个作用
# #1.执行sql
# #2.将查询的结果返回并保存在游标对象中
# cursor = db.cursor()

#使用游标对象调用execute方法执行sql语句
# cursor.execute("select * from empinfo")
#
# #取出游标对象数据的第一种方法
# one = cursor.fetchone()#通过游标对象调用fetchone方法取出游标对象中的第一条数据
# print(one)
#
# #取出游标对象数据的第二种方法
# all = cursor.fetchall()#通过游标对象调用fetchone方法取出游标对象中的所有条数据
# print(all)
#
# cursor.execute("insert into empinfo values ()")#游标对象一旦调用了excute方法执行sql时，则会将游标对象中原有的数据覆盖
# all1 = cursor.fetchall()
# print(all1)

import pymysql
from pymysql.cursors import DictCursor

class DB_Utiles():
    def __init__(self, host, port, user, password, database):
        """
        初始化数据库连接 :param host: 数据库主机地址
        :param port: 数据库端口
        :param user: 用户名
        :param password: 密码
        :param database: 数据库名
        """
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.port = port

        #建立连接，使用 utf8mb4 支持完整UTF-8编码
        self.db = pymysql.connect(
            host=self.host,
            port=self.port,
            user=self.user,
            password=self.password,
            database=self.database,
            charset='utf8mb4',
            cursorclass=DictCursor  # 返回字典格式，如 {'id': 1, 'name': '张三'}
        )
        self.cursor = self.db.cursor()

    def find_all(self, table_name):
        """
        查询表中所有数据
        :param table_name: 表名
        :return: 列表，每条记录是字典
        """
        self.cursor.execute(f'select * from {table_name}')
        return self.cursor.fetchall()

    def find_one(self, table_name, key, value):
        """
        查询单条记录
        :param table_name: 表名
        :param key: 列名
        :param value: 查询值
        :return: 单条记录字典或None
        """
        self.cursor.execute(f'select * from {table_name} where {key}=%s', (value,))
        return self.cursor.fetchone()

    def insert(self, table_name, data):
        """
        插入数据
        :param table_name: 表名
        :param data: 字典，如 {'empno': 9999, 'ename': '张三'}
        :return: 插入的自增ID
        """
        columns = ', '.join(data.keys())
        placeholders = ', '.join(['%s'] * len(data))
        values = tuple(data.values())
        sql = f'insert into {table_name} ({columns}) values ({placeholders})'
        self.cursor.execute(sql, values)
        self.db.commit()#用于提交事务，不用commit断开连接后会自动回滚
        return self.cursor.lastrowid

    def update(self, table_name, data, where):
        """
        更新数据
        :param table_name: 表名
        :param data: 要更新的字段和值，如 {'job': '工程师'}
        :param where: 条件，如 {'empno': 9999}
        :return: 影响行数
        """
        set_clause = ', '.join([f'{k}=%s' for k in data.keys()])
        where_clause = ' and '.join([f'{k}=%s' for k in where.keys()])
        values = tuple(list(data.values()) + list(where.values()))
        sql = f'update {table_name} set {set_clause} where {where_clause}'
        self.cursor.execute(sql, values)
        self.db.commit()
        return self.cursor.rowcount

    def delete(self, table_name, where):
        """
        删除数据
        :param table_name: 表名
        :param where: 条件，如 {'empno': 9999}
        :return: 影响行数
        """
        where_clause = ' and '.join([f'{k}=%s' for k in where.keys()])
        values = tuple(where.values())
        sql = f'delete from {table_name} where {where_clause}'
        self.cursor.execute(sql, values)
        self.db.commit()
        return self.cursor.rowcount

    def execute(self, sql, params=None):
        """
        执行自定义SQL
        :param sql: SQL语句
        :param params: 参数元组
        :return: 影响行数
        """
        self.cursor.execute(sql, params or ())
        self.db.commit()
        return self.cursor.rowcount

    def close(self):
        """关闭数据库连接"""
        self.cursor.close()
        self.db.close()



if __name__ == '__main__':
    db = DB_Utiles('43.134.133.119',3307,'root','123456','dcs71')
    # print(db.find_all('empinfo'))
    print(db.find_one('empinfo','empno','7901'))
    #data = {'empno':'7901','ename':'ruiqi','job':'职员','mgr':'7698','sal':'70000','deptno':'20'}
    #db.insert(table_name='empinfo', data=data)

