import json
import time
import re
from .getPublicData import *

def getRankData():
    cars = list(getAllCars())
    carData =[]
    for car in cars:
        # 1. 用正则提取价格中的数字部分（如"12.3万"提取为["12.3"]）
        car.price = re.findall('\d+\.\d+', car.price)
        # 2. 用"-"拼接列表中的元素（如果是区间价如"10.5-15.8万"，会变成"10.5-15.8"）
        car.price = '-'.join(car.price)
        # 3. 把清洗后的数据追加到列表中
        carData.append({
            'brand': car.brand,
            'rank': car.rank,
            'carImg': car.carImg,
            'manufacturer': car.manufacturer,
            'carModel': car.carModel,
            'price': car.price,
            'saleVolume': car.saleVolume,
            'marketTime': car.marketTime,
            'insure': car.insure  # 这里需要注意：字典最后一个键值对后面不要加逗号
        })
    # print(carData[0])
    return carData