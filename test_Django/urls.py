from django.urls import path
from .views import index, animales, armas, consumibles, flora, historia, construcciones, misiones, enemigos, forowiki, inicio_sesion, registro, logros, lugares, cuenta, recuperar_contrasena

urlpatterns = [
    path('', index, name='index'),
    path('animales/', animales, name='animales'),
    path('armas/', armas, name='armas'),
    path('consumibles/', consumibles, name='consumibles'),
    path('Flora/', flora, name='flora'),
    path('historia/', historia, name='historia'),
    path('construcciones/', construcciones, name='construcciones'),
    path('misiones/', misiones, name='misiones'),
    path('enemigos/', enemigos, name='enemigos'),
    path('forowiki/', forowiki, name='forowiki'),
    path('inicio_sesion/', inicio_sesion, name='inicio_sesion'),
    path('registro/', registro, name='registro'),
    path('logros/', logros, name='logros'),
    path('lugares/', lugares, name='lugares'),
    path('cuenta/', cuenta, name='cuenta'),
    path('recuperar_contrasena/', recuperar_contrasena, name='recuperar_contrasena'),
]
