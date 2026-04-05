from django.core.paginator import Paginator
from django.shortcuts import get_list_or_404, render
from django.views.generic import DetailView, ListView
from supplies.models import Products
from supplies.utils import q_search
from django.http import Http404
from django.shortcuts import render
# Create your views here.


class CatalogView(ListView):
    model=Products
    template_name='supplies/catalog.html'
    context_object_name = 'products'
    paginate_by=3
    allow_empty = False

    def get_queryset(self):
        category_slug=self.kwargs.get('category_slug')
        on_sale = self.request.GET.get('on_sale')
        order_by = self.request.GET.get('order_by')
        query = self.request.GET.get('q')


        if category_slug=='vse-tovary':
            products=Products.objects.all()
        elif query:
            products=q_search(query)     
        else:
            products = Products.objects.filter(category__slug=category_slug)
            if not products.exists():
                raise Http404()

        if on_sale:
            products=products.filter(discount__gt=0)
        if order_by and order_by!='default':
            products=products.order_by(order_by)
        return products

    def get_context_data(self, **kwargs):
        context= super().get_context_data(**kwargs)
        context['title']= 'Home - Каталог'
        # context['slug_url']= self.kwargs.get('category_slug')
        context['slug_url']=self.kwargs.get('category_slug')
        return context

# def catalog(request,category_slug=None):

#     page = request.GET.get('page',1)
#     on_sale = request.GET.get('on_sale',None)
#     order_by = request.GET.get('order_by',None)
#     query = request.GET.get('q',None)

#     if category_slug=='vse-tovary':
#         products=Products.objects.all()
#     elif query:
#         products=q_search(query)     
#     else:
#         goods = Products.objects.filter(category__slug=category_slug)
#         if not goods.exists():
#             raise Http404()

#     if on_sale:
#          products=products.filter(discount__gt=0)
#     if order_by and order_by!='default':
#          products=products.order_by(order_by)

#     paginator = Paginator(products,3)
#     current_page = paginator.page(page)
#     context ={
#         'title': 'Home - Каталог',
#         'products': current_page,
#         'slug_url': category_slug
#     }
#     return render(request,'supplies/catalog.html',context)


class SupplieView(DetailView):
    # model=Products
    template_name='supplies/product.html'
    slug_url_kwarg='supplie_slug'
    context_object_name='product'
    def get_object(self, queryset = None):
        product = Products.objects.get(slug=self.kwargs.get(self.slug_url_kwarg))
        return product
    def get_context_data(self, **kwargs):
        context= super().get_context_data(**kwargs)
        context['title'] = self.object.name
        return context


# def supplie(request,supplie_slug):
#     product = Products.objects.get(slug=supplie_slug)
#     context ={
#         'product': product
#     }
#     return render(request,'supplies/product.html',context)