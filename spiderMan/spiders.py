from os.path import exists

import requests
from lxml import etree
import os
import csv
import json
import time
import re
import pandas as pd
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE','汽车大屏可视化.settings')
django.setup()
from myApp.models import CarInfo


class spider(object):
    def __init__(self):
        self.spiderUrl = 'https://www.dongchedi.com/motor/pc/car/rank_data?aid=1839&app_name=auto_web_pc&city_name=%E6%AD%A6%E6%B1%89&count=10&month=&new_energy_type=&rank_data_type=11&brand_id=&price=&manufacturer=&series_type=&nation=0&msToken=1e5NXD_obPLDLYCFXmcAVvWFqxKmcK2NgHgpj7M1lN1qaShbuxSd7w5sTz84ZNnBHAsrXgkGEaeMx92QMxf5OVcg-4hHkHBKkMXmbQangyLoP8tMKasZ3gfeojNvlix6NrwlXgnB0WQonD5mkswNI4QNRUaISg8tcRLwzbiElHaHGUXefkd6Yw%3D%3D&a_bogus=Qy0RgeSJEZ8cP3CG8KNK9-dU0A6MNsWy%2FpiobegkSOY8ahFcw6P6-xSpnxFgD9Sl9mB929rHTn-MODdcu9Xz1IHpqmkvSY0bf4%2FC90mo0qqdYtU%2FLqRFC80zFwMGlRti-ACCEI85Uss76x%2F5IHV2lppGS5TERmS2WNM5dMt9jDS83PgTVndIe3jWbq6%3D'
        self.headers = {
            'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0'
        }


    def init(self):
        if not os.path.exists('./temp.csv'):
            with open('./temp.csv','a',newline='',encoding='utf-8') as wf:
                write = csv.writer(wf)          #创建一个CSV 写入工具，专门用来写表格数据
                write.writerow(["brand","carName","carImg","saleVolume","price","manufacturer","rank",
                                "carModel","energyType","marketTime","insure"])




    def get_page(self):
        with open('./spiderPage.txt','r',encoding='utf-8') as r_f:
            return r_f.readlines()[-1].strip()

    def set_page(self,newPage_count):
        with open('./spiderPage.txt','a',encoding='utf-8') as a_f:
            a_f.write('\n'+str(newPage_count))




    def main(self):
        count = self.get_page()
        params = {
            'offset':int(count)
        }

        print(f'数据从第{int(count) +1}开始爬取！')
        # 1. 发送请求获取数据
        response = requests.get(self.spiderUrl, headers=self.headers,params = params)
        pageJson = response.json()

        # 2. 提取汽车列表数据
        car_list = pageJson['data']['list']
        # print(car_list)
        # print("成功获取到汽车数量：", len(car_list))
        # self.set_page(int(count)+10)

        try:
            for index, car in enumerate(car_list):
                carData = []
                print("正在爬取第%d" % (index + 1) + "数据...")
                # print(index + 1, "：", car['brand_name'], car['series_name'])
                carData.append(car['brand_name'])
                carData.append(car['series_name'])
                carData.append(car['image'])
                carData.append(car['count'])
                price = []
                # print(car['min_price'])
                price.append(car['min_price'])
                price.append(car['max_price'])
                carData.append(price)
                # print(carData)
                carData.append(car['sub_brand_name'])
                carData.append(car['rank'])  # 排名
                # print(carData)

                headers = {
                    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36 Edg/149.0.0.0'
                }

                carNumber = car['series_id']
                infoHTML = requests.get(f'https://www.dongchedi.com/auto/params-carIds-x-{carNumber}', headers=headers)

                infoHTMLpath = etree.HTML(infoHTML.text)
                if infoHTMLpath is None:
                    print("❌ HTML解析失败，跳过")
                    cartModel = ""
                else:
                    cartModel = infoHTMLpath.xpath("//div[@data-row-anchor='jb']/div[2]/div/text()")[0]

                # cartModel = infoHTMLpath.xpath("//div[@data-row-anchor='jb']/div[2]/div/text()")
                # print(cartModel)
                carData.append(cartModel)

                energyType = infoHTMLpath.xpath("//div[@data-row-anchor='fuel_form']/div[2]/div/text()")[0]
                # print(energyType)
                carData.append(energyType)

                marketTime = infoHTMLpath.xpath("//div[@data-row-anchor='market_time']/div[2]/div/text()")[0]
                # print(marketTime)
                carData.append(marketTime)

                insure = infoHTMLpath.xpath("//div[@data-row-anchor='period']/div[2]/div/text()")[0]
                # print(insure)
                carData.append(insure)

                print(carData)

                self.save_to_csv(carData)
        except:
            pass


        self.set_page(int(count) + 10)
        self.main()

            # break
        # //div[@data-row-anchor='jb']/div[2]/div/text()

    def save_to_csv(self,resultData):
        with open('./temp.csv','a',newline='',encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(resultData)

    def clear_csv(self):
        df = pd.read_csv('temp.csv')
        df.dropna(inplace=True)
        df.drop_duplicates(inplace=True)
        print("总数量为%d" % df.shape[0])
        return df.values


    def save_to_sql(self):
        data = self.clear_csv()
        for car in data:
            CarInfo.objects.create(
                brand=car[0],
                carName=car[1],
                carImg=car[2],
                saleVolume=car[3],
                price=car[4],
                manufacturer=car[5],
                rank=car[6],
                carModel=car[7],
                energyType=car[8],
                marketTime=car[9],
                insure=car[10]
            )




if __name__ == '__main__':
    spiderObj = spider()
    # spiderObj.init()
    spiderObj.main()

    # spiderObj.save_to_sql()