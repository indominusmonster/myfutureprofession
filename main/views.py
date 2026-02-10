from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def index(request) -> HttpResponse:
    context = {
        'title': 'Home',
        'context': 'начнем с домашней страницы',
        'list': ['first','second'],
        'dict': {'value': 2},
        'bool': True
    }
    return render(request,'main/index.html',context)

def about(request) -> HttpResponse:
    return HttpResponse('page about')