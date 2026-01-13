from lesson.HTMLTestRunnerNew import HTMLTestRunner


def twoSum(nums, target):
    index_map = {}
    for i, j in enumerate(nums):
        if target - j in index_map:
            return [index_map[target - j], i]
        index_map[j] = i
    return []

def isPalindrome(x):
    if x == x[::-1]:
        return True

def romanToInt(s):
    dict1 = {'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
    num = 0
    list1 = list(s)
    for i in range(0,len(list1)-1):
        if dict1[list1[i]]<dict1[list1[i+1]]:
            num -= dict1[list1[i]]
        else:
            num += dict1[list1[i]]
    num += dict1[list1[-1]]
    return num


def longestCommonPrefix(strs):
    if not strs:
        return ""
    for i in range(len(strs[0])):
        char = strs[0][i]  # 基准字符串的第i个字符
        for s in strs[1:]:
            if i >= len(s) or s[i] != char:
                return strs[0][:i]  # 返回前i个字符
        return strs[0]

# def removeDuplicates(nums):
#     List1 = []
#     count = 0
#     count1 = 0
#     for i in nums:
#         if i not in List1:
#             count += 1
#             List1.append(i)
#         else:
#             count1 += 1
#     for i in range(0,count1-1):
#         List1.append('_')
#     return count,List1
#
# print(removeDuplicates([0,0,1,1,1,2,2,3,3,4]))
# def removeDuplicates(nums):
#     for i in range(len(nums)-1,0,-1):
#         if nums[i] == nums[i-1]:
#             nums.pop(i)
#     return len(nums)



# str1 = 'aaabbbcsdkjdksabbbabaabbbb'
# str2 = 'ab'
# str3 = str1.replace(str2,'')
# print(str3)
# str4 = str3.replace(str2,'')
# print(str4)
# str5 = str4.replace(str2,'')
# print(str5)

# name = '小周'
# age = 18
# print(name+age)
# print(f"{name} {age}")
# print(f"姓名为：{name} 年龄为{age}")
# print(f"name=")

# str1 = "姓名为{name} 年龄为{age}".format(name = "rich", age = 18)
# print(str1)

import unittest
from selenium import webdriver
from time import *

class Baidu_Search(unittest.TestCase):
    def setUp(self) -> None:
        self.driver = webdriver.Chrome()
        self.driver.get("http://www.baidu.com")
        self.driver.maximize_window()
        sleep(3)

    def tearDown(self) -> None:
        sleep(3)
        self.driver.find_element_by_id('chat-submit-button').click()
        sleep(5)
        self.driver.quit()

    def test_01_dcs(self):
        self.driver.find_element_by_id('chat-textarea').send_keys('dcs')
        sleep(3)

    def test_02_selenium(self):
        self.driver.find_element_by_id('chat-textarea').send_keys('selenium')
        sleep(3)

    def test_03_python(self):
        self.driver.find_element_by_id('chat-textarea').send_keys('python')
        sleep(3)

if __name__ == '__main__':
    discover = unittest.defaultTestLoader.discover('start_dir', pattern='practice8.py')
    runner = HTMLTestRunner












