from django.shortcuts import render
from supplies.models import Products
# Create your views here.
def catalog(request):
    products=Products.objects.all()
    context ={
        'title': 'Home - Каталог',
        'products': products
    }
    return render(request,'supplies/catalog.html',context)

def supplie(request,supplie_slug):
    product = Products.objects.get(slug=supplie_slug)
    context ={
        'product': product
    }
    return render(request,'supplies/product.html',context=context)