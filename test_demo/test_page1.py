# -*- coding: utf-8 -*-
# Time : 2025/8/12 21:59
# Author : wsyyy
# File : test_page1.py
# Desc :
import unittest
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from time import sleep
from objectpage.login_page import LoginPage
from config.config_01 import url,driver_path,system_version

from log.log_01 import loggers

class LoginCases(unittest.TestCase):  #登录
    @classmethod
    def setUpClass(cls):
        print('打开浏览器')
        e = Service(executable_path=driver_path)
        cls.driver = webdriver.Edge(service=e)
        cls.driver.maximize_window()
        cls.driver.get(url)
       # LoginPage:它接收 cls.driver 作为参数，用于关联浏览器驱动，实现对页面的自动化操作。
        cls.loginpage=LoginPage(cls.driver)

    @classmethod
    def tearDownClass(cls):
        print('关闭浏览器')
        cls.driver.quit()


    def test_1(self):
        '''
        有效登录
        '''
        self.loginpage.input_username('admin')
        sleep(1)
        self.loginpage.input_password('sbkill1rqlb6x')
        sleep(1)
        self.loginpage.click_login()
        sleep(1)

        # try:
        self.assertIn('地盘 - 禅道',self.driver.title,'登录页面不显示')
        # except:
        #     print('登录页面不显示')

        loggers.info("登陆成功")

    # @unittest.skip('不执行用例')
    @unittest.skipIf(system_version=='1.1',reason='版本号为1.1的不执行')
    def test_2(self):
        '''
        点击到人员
        '''
        self.driver.find_element(By.XPATH, '/html/body/div[1]/nav/ul[1]/li[13]/a').click()
        sleep(2)