from django.urls import path, re_path
from myApp import views

urlpatterns = [
    # path('index/', views.index, name='index'),
    path('center/', views.center, name='center'),
    path('centerLeft/', views.centerLeft, name='centerLeft'),
    path('centerRight/', views.centerRight, name='centerRight'),
    path('centerRightChange/<int:energyType>', views.centerRightChange, name='centerRightChange'),
    path('bottomLeft/', views.bottomLeft, name='bottomLeft'),
    path('bottomRight/', views.bottomRight, name='bottomRight'),
    # path('login/', views.login, name='login')
]