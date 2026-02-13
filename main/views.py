from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def index(request) -> HttpResponse:
    context = {
        'title': 'Home-Главная',
        'content': 'Магазин мебели HOME',
        'footer': 'Copyright &copy; Home Python Hub Studio 2023'
    }
    return render(request,'main/index.html',context)

def about(request) -> HttpResponse:
    return HttpResponse('page about')