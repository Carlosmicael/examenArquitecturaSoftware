# Create your models here.
from django.db import models
from productos.models import Producto


class Feria(models.Model):
    nombre = models.CharField(max_length=100)
    lugar = models.CharField(max_length=100)
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()

    def __str__(self):
        return self.nombre


class Evento(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    fecha = models.DateField()

    def __str__(self):
        return self.nombre


class ProductoDestacado(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    evento = models.ForeignKey(Evento, on_delete=models.SET_NULL, null=True, blank=True)
    feria = models.ForeignKey(Feria, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.producto.nombre
