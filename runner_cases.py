# -*- coding: utf-8 -*-
# Time : 2025/8/12 22:01
# Author : wsyyy
# File : runner_cases.py
# Desc :
import unittest
from BeautifulReport import BeautifulReport

suite=unittest.defaultTestLoader.discover(start_dir='./test_demo',pattern='test_page1.py')   # test文件都执行
# runner=unittest.TextTestRunner()
# runner.run(suite)

result=BeautifulReport(suite)
result.report(description='系统登录的测试报告',filename='第一轮测试报告',report_dir='./report')