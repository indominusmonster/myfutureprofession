from django.urls import path
from supplies import views

app_name='catalog'

urlpatterns = [
    path('search/',views.CatalogView.as_view(),name='search'),
    path('<slug:category_slug>/',views.CatalogView.as_view(),name='index'),
    path('supplie/<slug:supplie_slug>',views.SupplieView.as_view(),name='supplie')  
]