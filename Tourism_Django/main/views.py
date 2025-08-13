
from django.shortcuts import render

def index(request):
    data = {
        'title': 'Головна сторінка',
        'values': ['Some', 'Hello', '123'],
        'obj': {
            'Море': 'Одеса',
            'Гори': 'Карпати',
            'Ліси та Озера': 'Північ України',
        }
    }
    return render(request, 'main/index.html',data)

def about(request):
    return render(request, 'main/about.html')
# Create your views here.
