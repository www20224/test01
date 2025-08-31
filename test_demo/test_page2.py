# -*- coding: utf-8 -*-
# Time : 2025/8/12 21:59
# Author : wsyyy
# File : test_page2.py
# Desc :
import unittest

class UserCases(unittest.TestCase):   #用户
    @classmethod
    def setUpClass(cls):
        print('打开浏览器')

    @classmethod
    def tearDownClass(cls):
        print('关闭浏览器')

    def test_1(self):
        print('用户第一个测试用例')

    def test_2(self):
        print('用户第二个测试用例')