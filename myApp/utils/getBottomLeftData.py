import json
import time
from .getPublicData import *
import re

def getSquareData():
    cars = list(getAllCars())
    carsVolume = {}
    for i in cars:
        if carsVolume.get(i.carName, -1) == -1:
            carsVolume[i.carName] = int(i.saleVolume)
        else:
            carsVolume[i.carName] += int(i.saleVolume)
    carSortVolume = sorted(carsVolume.items(), key=lambda x: x[1], reverse=True)[:12]
    print(carSortVolume)
    brandList = []
    volumeList = []
    priceList = []
    for i in carSortVolume:
        brandList.append(i[0])
        volumeList.append(i[1])

    for i in cars[:12]:
        i.price = re.findall('\d+\.\d+', i.price)
        i.price = i.price[0]
        priceList.append(float(i.price))
    # print(brandList,volumeList,priceList)
    return brandList, volumeList, priceList