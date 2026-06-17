from django.http import JsonResponse,HttpResponse
from django.shortcuts import render
from .utils import getPublicData
from .utils import getCenterData
from .utils import getCenterleftData
from .utils import getBottomLeftData
from .utils import getCenterRightData
from .utils import getCenteChangeData
from .utils import getBottomRightData

def index(request):
    return render(request, 'index.html')

def center(request):
    if request.method == 'GET':
        sumCar,higtVolume,topCar,mostModel,mostBrand,averagePrice,highPrice = getCenterData.getBaseData()
        lastSortlist = getCenterData.getRollData()
        oilRate, electricRate, mixRate = getCenterData.getTypeRate()
        return JsonResponse({
            'sumCar': sumCar,
            'highVolume': higtVolume,
            'topCar': topCar,
            'mostModel': mostModel,
            'mostBrand': mostBrand,
            'averagePrice': averagePrice,
            'highPrice': highPrice,
            'lastSortlist': lastSortlist,
            'oilRate': oilRate,
            'electricRate': electricRate,
            'mixRate': mixRate
        })

def centerLeft(request):
    if request.method == 'GET':
        lastPieList = getCenterleftData.getPieBrandData()
        return JsonResponse({
            'lastPieList': lastPieList
        })



def bottomLeft(request):
    if request.method == 'GET':
        brandList,volumeList,priceList = getBottomLeftData.getSquareData()
        return JsonResponse({
            'brandList':brandList,
            'volumeList':volumeList,
            'priceList':priceList
        })


def centerRight(request):
    if request.method == 'GET':
        realData = getCenterRightData.getPriceSortData()
        return JsonResponse({
            'realData':realData
        })

def centerRightChange(request,energyType):
    if request.method == 'GET':
        oilData, electricDataData = getCenteChangeData.getCircleData()
        realData = []
        if energyType == 1:
            realData = oilData
        else:
            realData = electricDataData
        return JsonResponse({
           'realData':realData
        })


def bottomRight(request):
    if request.method == 'GET':
        carData = getBottomRightData.getRankData()
        return JsonResponse({
            'carData':carData
        })
#
# def login(request):
#     return render(request, 'login.html')
