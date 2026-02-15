from django.urls import path
from supplies import views

app_name='catalog'

urlpatterns = [
    path('',views.catalog,name='index'),
    path('supplie/',views.supplie,name='supplie')
]