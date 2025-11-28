from django.urls import path
from . import views
# app_name define el namespace de la aplicación
app_name = 'blog'
urlpatterns = [
# path(ruta, vista, nombre)
path('', views.inicio, name='inicio'),
# '' significa la raíz de la aplicación
path('saludo//', views.saludo, name='saludo'),
# captura texto de la URL y lo pasa como parámetro
]