from ..models import *


"""
3. objects.all() 就是查这张表

  - CarInfo.objects — Django 自动给的管理器，负责和数据库打交道
  - .all() — 生成一条 SQL：SELECT * FROM CarInfo，然后执行
Django 连接哪个数据库？看 settings.py 里的 DATABASES 配置。


所以完整链路是：

  爬虫 spiders.py              Django 视图 views.py
        ↓                             ↓
  CarInfo.objects.create(...)    CarInfo.objects.all()
        ↓                             ↓
        └──────→  MySQL 数据库 cartdata 的 CarInfo 表 ←──────┘


"""
def getAllCars():
    return CarInfo.objects.all()