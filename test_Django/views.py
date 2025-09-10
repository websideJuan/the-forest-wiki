from django.shortcuts import render

# Create your views here.

def index(request):
    
    return render(request, 'test_Django/index.html' )

def animales(request):
    return render(request, 'test_Django/animales.html' )

def armas(request):
    return render(request, 'test_Django/armas.html' )

def consumibles(request):
    return render(request, 'test_Django/consumibles.html' )
def flora(request):
    return render(request, 'test_Django/Flora.html' )
def historia(request):
    return render(request, 'test_Django/historia.html' )
def construcciones(request):
    return render(request, 'test_Django/construcciones.html' )
def misiones(request):
    return render(request, 'test_Django/misiones.html' )
def enemigos(request):
    return render(request, 'test_Django/enemigos.html' )
def forowiki(request):
    return render(request, 'test_Django/forowiki.html' )
def inicio_sesion(request):
    return render(request, 'test_Django/inicio_sesion.html' )
def registro(request):
    return render(request, 'test_Django/registro.html' )
def logros(request):
    return render(request, 'test_Django/logros.html' )
def lugares(request):
    return render(request, 'test_Django/lugares.html' )
def cuenta(request):
    return render(request, 'test_Django/cuenta.html' )
def recuperar_contrasena(request):
    return render(request, 'test_Django/recuperar_contrasena.html' )
