# -*- coding: utf-8 -*-
# Time : 2025/8/13 15:18
# Author : wsyyy
# File : login_page.py
# Desc :

from selenium.webdriver.common.by import By

class LoginPage:
    def __init__(self,driver):
        self.account_elem=By.ID,'account'
        self.password_elem=By.NAME, 'password'
        self.login_elem=By.ID, 'submit'
        self.driver=driver # 将driver存进来

    def input_username(self,username):
        # 里面只有自己敲，没有提示，*代表多个元素即可变
        self.driver.find_element(*self.account_elem).clear()   # 清空
        self.driver.find_element(*self.account_elem).send_keys(username)

    def input_password(self,password):
        # 里面只有自己敲，没有提示，*代表多个元素即可变

        self.driver.find_element(*self.password_elem).clear()   # 清空
        self.driver.find_element(*self.password_elem).send_keys(password)

    def click_login(self):
        self.driver.find_element(*self.login_elem).click()