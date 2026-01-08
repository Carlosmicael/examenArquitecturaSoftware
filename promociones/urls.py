from django.urls import path
from . import views

urlpatterns = [
    path('feria/registrar/', views.registrar_feria, name='registrar_feria'),
    path('evento/registrar/', views.registrar_evento, name='registrar_evento'),
    path('destacado/registrar/', views.registrar_producto_destacado, name='registrar_producto_destacado'),
    path('', views.menu_promociones, name='menu_promociones'),

]
