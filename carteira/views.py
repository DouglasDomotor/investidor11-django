from django.shortcuts import render

def index(request):
    return render(request, 'carteira/index.html')
