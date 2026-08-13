from rcb.views import *
from django.urls import path
app_name = "somthing"

urlpatterns = [
    
    path('captain/', captain , name="captain"),
    path('visecaptin/', visecaptain, name="visecaptin"),
    
]