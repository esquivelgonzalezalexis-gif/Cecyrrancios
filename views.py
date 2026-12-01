from django.shortcuts import render

def inicio(request):
    return render(request, 'inicio.html')

def cantantes(request):
    return render(request, 'cantantes.html')

def peliculas(request):
    return render(request, 'peliculas.html')

def series(request):
    return render(request, 'series.html')
# Create your views here.
