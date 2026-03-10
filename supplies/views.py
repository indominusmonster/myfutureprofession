from django.core.paginator import Paginator
from django.shortcuts import get_list_or_404, render
from supplies.models import Products
from supplies.utils import q_search
# Create your views here.
def catalog(request,category_slug=None):

    page = request.GET.get('page',1)
    on_sale = request.GET.get('on_sale',None)
    order_by = request.GET.get('order_by',None)
    query = request.GET.get('q',None)

    if category_slug=='vse-tovary':
        products=Products.objects.all()
    elif query:
        products=q_search(query)     
    else:
        products=get_list_or_404(Products.objects.filter(category__slug=category_slug))

    if on_sale:
         products=products.filter(discount__gt=0)
    if order_by and order_by!='default':
         products=products.order_by(order_by)

    paginator = Paginator(products,3)
    current_page = paginator.page(page)
    context ={
        'title': 'Home - Каталог',
        'products': current_page,
        'slug_url': category_slug
    }
    return render(request,'supplies/catalog.html',context)

def supplie(request,supplie_slug):
    product = Products.objects.get(slug=supplie_slug)
    context ={
        'product': product
    }
    return render(request,'supplies/product.html',context=context)