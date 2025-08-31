# -*- coding: utf-8 -*-
# Time : 2025/8/13 17:09
# Author : wsyyy
# File : log_01.py
# Desc :
import logging

# 创建日志器
loggers=logging.getLogger('samplelog')  #自己取一个名字samplelog
loggers.setLevel(logging.INFO)

# 创建处理器
format=logging.Formatter("%(asctime)s %(filename)s %(levelname)s %(message)s")
f=logging.FileHandler(r'E:\ruance\pathon\3\no1\webrev\log',mode='a',encoding='utf-8')
f.setLevel(logging.INFO)
f.setFormatter(format)

# 添加处理器到日志器
loggers.addHandler(f)