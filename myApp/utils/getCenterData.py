# 设置 Django 环境变量，指向你的项目配置文件
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', '汽车大屏可视化.settings')  # 例如：'myProject.settings'
django.setup()



import json
import time
from .getPublicData import *



def getBaseData():
    cars = list(getAllCars())
    sumCar = len(cars)
    higtVolume = cars[0].saleVolume
    topCar = cars[0].carName
    carModels = {}
    maxModel = 0
    mostModel = ''
    for i in cars:
        if carModels.get(i.carModel,-1) ==-1:
            carModels[str(i.carModel)] = 1
        else:
            carModels[str(i.carModel)] += 1

    carModels = sorted(carModels.items(),key=lambda x:x[1],reverse=True)
    mostModel = carModels[0][0]

    carBrands = {}
    maxBrand = 0
    mostBrand = ''
    for i in cars:
        if carBrands.get(i.brand,-1) ==-1:
            carBrands[str(i.brand)] = 1
        else:
            carBrands[str(i.brand)] += 1

    for k,v in carBrands.items():
        if v >maxBrand:
            maxBrand = v
            mostBrand  = k


    carPrices ={}
    averagePrice = 0
    sumPrice = 0

    for i in cars:
        try:
            price_list = json.loads(i.price.replace("'", '"'))
            x = float(price_list[0]) + float(price_list[1])
            sumPrice += x
        except (json.JSONDecodeError, ValueError, IndexError, TypeError):
            pass
    averagePrice = round(sumPrice / (sumCar * 2), 2) if sumCar > 0 else 0

    # 车辆最高销售额
    highPrice = 0
    for i in cars:
        try:
            price_list = json.loads(i.price.replace("'", '"'))
            max_p = float(price_list[1])
            if max_p > highPrice:
                highPrice = max_p
        except (json.JSONDecodeError, ValueError, IndexError, TypeError):
            pass

    return sumCar,higtVolume,topCar,mostModel,mostBrand,averagePrice,highPrice



def getRollData():
    cars = list(getAllCars())
    # 品牌  创建一个空字典
    # 用途：用来统计每个汽车品牌出现的次数
    carBrands = {}
    for i in cars:
        if carBrands.get(i.brand,-1) ==-1:
            carBrands[str(i.brand)] = 1       #如果字典里有这个品牌 → 返回对应数量,如果没有 → 返回你写的默认值 -1意思：判断这个品牌是否第一次出现

        else:
            carBrands[str(i.brand)] += 1

    brandList = [(value,key) for key,value in carBrands.items()]
    brandList = sorted(brandList,reverse=True)[:10]
    sortDict = {i[1]:i[0] for i in brandList}
    lastSortlist = []
    for k,v in sortDict.items():
        lastSortlist.append(
            {
                'name':k,
                'value':v
            }
        )
    print(lastSortlist)
    return lastSortlist



def getTypeRate():
    cars = list(getAllCars())
    # 统计能源类型
    carTypes = {}
    for i in cars:
        energy_type = str(i.energyType)
        if carTypes.get(energy_type, -1) == -1:
            carTypes[energy_type] = 1
        else:
            carTypes[energy_type] += 1
    # 打印结果（调试用）
    print(carTypes)
    # 返回统计结果，供大屏可视化使用

    oilRare = round(carTypes['汽油'] / 496 * 100, 2)
    electricRate = round(carTypes['纯电动'] / 496 * 100, 2)
    mixRate = round(((496 - carTypes['汽油'] - carTypes['纯电动']) / 496 * 100), 2)
    print(oilRare, electricRate, mixRate)
    return oilRare, electricRate, mixRate

if __name__ == "__main__":
    # getBaseData()
    # getRollData()
    getTypeRate()
