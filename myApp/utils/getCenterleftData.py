import json
import time
from .getCenterData import *


def getPieBrandData():
    cars = list(getAllCars())
    carsVolume = {}
    for i in cars:
        if carsVolume.get(i.brand,-1) == -1:
            carsVolume[str(i.brand)] = int(i.saleVolume)       #给新品牌初始化计数为 1
        else:
            carsVolume[str(i.brand)] += int(i.saleVolume)

    # 正确写法：同时排序键和值，保留对应关系
    carsVolume = sorted(carsVolume.items(), key=lambda x: x[1], reverse=True)
    # 调整为 (值, 品牌) 格式
    carsVolume = [(v, k) for k, v in carsVolume]

    sortDict = {i[1]: i[0] for i in carsVolume}
    lastPieList = []
    for k, v in sortDict.items():
        lastPieList.append(
            {
                'name': k,
                'value': v
            }
        )

    # print(lastPieList)
    return lastPieList[:10]
