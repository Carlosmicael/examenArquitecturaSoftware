from django.urls import path
from . import views

urlpatterns = [
    path('registrar/', views.registrar_pedido, name='registrar_pedido'),
    path('lista/', views.lista_pedidos, name='lista_pedidos'),
]
