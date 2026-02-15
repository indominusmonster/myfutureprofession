from django.shortcuts import render

# Create your views here.
def catalog(request):
    return render(request,'supplies/catalog.html')

def supplie(request):
    return render(request,'supplies/product.html')