from django.shortcuts import render


# Muestra la página de inicio de la aplicación
def inicio(request):
    return render(request, 'principal/index.html')


# Muestra la página Acerca de la aplicación
def acerca(request):
    return render(request, 'principal/acerca.html')


# Muestra la página de contacto de la aplicación
def contacto(request):
    return render(request, 'principal/contacto.html')