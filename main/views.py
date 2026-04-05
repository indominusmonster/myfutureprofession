from django.shortcuts import render
from django.http import HttpResponse
from django.views.generic import TemplateView

from supplies.models import Categories

# Create your views here.
class IndexView(TemplateView):
    template_name= 'main/index.html'
    def get_context_data(self, **kwargs):
        context= super().get_context_data(**kwargs)
        context['title'] = 'Home-Главная'
        context['content']= 'Магазин мебели HOME'
        return context


# def index(request) -> HttpResponse:
    
#     context = {
#         'title': 'Home-Главная',
#         'content': 'Магазин мебели HOME',
#     }
#     return render(request,'main/index.html',context)
class AboutView(TemplateView):
    template_name= 'main/about.html'
    def get_context_data(self, **kwargs):
        context= super().get_context_data(**kwargs)
        context['title'] = 'Home-О нас'
        context['content']= 'О нас'
        context['text_on_page']='у нас столы с автосбором, не запутаетесь в инструкции) и стулья из неломающейся древесины'
        return context

# def about(request) -> HttpResponse:
#     context = {
#         'title': 'Home-О нас',
#         'content': 'О нас',
#         'text_on_page': 'у нас столы с автосбором, не запутаетесь в инструкции) и стулья из неломающейся древесины'
#     }
#     return render(request,'main/about.html',context)