

from django.urls import path
from .views import lista_usuarios

urlpatterns = [
    path('', lista_usuarios, name='home'),     # raíz
    path('usuarios/', lista_usuarios, name='usuarios_list'),
]
