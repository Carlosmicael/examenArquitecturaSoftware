from django.contrib import admin
from .models import Feria, Evento, ProductoDestacado

# Register your models here.
admin.site.register(Feria)
admin.site.register(Evento)
admin.site.register(ProductoDestacado)
