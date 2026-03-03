from django.shortcuts import render
from django.http import HttpResponse

from supplies.models import Categories

# Create your views here.
def index(request) -> HttpResponse:
    categories=Categories.objects.all()
    context = {
        'title': 'Home-Главная',
        'content': 'Магазин мебели HOME',
        'categories': categories
    }
    return render(request,'main/index.html',context)

def about(request) -> HttpResponse:
    context = {
        'title': 'Home-О нас',
        'content': 'О нас',
        'text_on_page': 'у нас столы с автосбором, не запутаетесь в инструкции) и стулья из неломающейся древесины'
    }
    return render(request,'main/about.html',context)