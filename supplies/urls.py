from django.urls import path
from supplies import views

app_name='catalog'

urlpatterns = [
    path('<slug:category_slug>/',views.catalog,name='index'),
    path('<slug:category_slug>/<int:page>/',views.catalog,name='index'),
    path('supplie/<slug:supplie_slug>',views.supplie,name='supplie')  
]