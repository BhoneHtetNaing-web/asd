from django.urls import path
from .views import Home_View
# from .views import *
urlpatterns = [
    # path('dashboard/', Dashboard, name='Dashboard'),
    path('index/',Home_View, name='home'),
]